"""Fine-tune CodeBERT (microsoft/codebert-base) as a sink-slice classifier.

Output: models/codebert-sqli/ (HF format) and results/codebert_synthetic.json
"""
import json
import os
import random
import sys
import time

import numpy as np
import torch
from torch.utils.data import DataLoader
from transformers import AutoModelForSequenceClassification, AutoTokenizer, get_linear_schedule_with_warmup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from train_classical import metrics  # noqa: E402

BASE = "microsoft/codebert-base"
OUT = os.path.join(ROOT, "models", "codebert-sqli")
SEED, EPOCHS, BS, LR, MAXLEN = 623, 3, 16, 2e-5, 256


def finetune(train_items, epochs=EPOCHS, seed=SEED, verbose=False):
    """Fine-tune a fresh CodeBERT on [{'text','label'}]. Returns (model, tokenizer, device)."""
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    tok = AutoTokenizer.from_pretrained(BASE)
    model = AutoModelForSequenceClassification.from_pretrained(BASE, num_labels=2)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(dev)

    def collate(batch):
        enc = tok([b["text"] for b in batch], truncation=True, max_length=MAXLEN, padding=True, return_tensors="pt")
        enc["labels"] = torch.tensor([b["label"] for b in batch])
        return enc
    dl = DataLoader(train_items, batch_size=BS, shuffle=True, collate_fn=collate)
    opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.01)
    steps = epochs * len(dl)
    sch = get_linear_schedule_with_warmup(opt, int(0.06 * steps), steps)
    scaler = torch.amp.GradScaler("cuda", enabled=dev == "cuda")
    for ep in range(epochs):
        model.train()
        for b in dl:
            b = {k: v.to(dev) for k, v in b.items()}
            with torch.autocast(device_type="cuda", dtype=torch.float16, enabled=dev == "cuda"):
                loss = model(**b).loss
            opt.zero_grad()
            scaler.scale(loss).backward()
            scaler.unscale_(opt)
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            scaler.step(opt); scaler.update(); sch.step()
    return model, tok, dev


def predict_texts(model, tok, dev, texts):
    model.eval()
    probs = []
    with torch.no_grad():
        for i in range(0, len(texts), 64):
            enc = tok(texts[i:i + 64], truncation=True, max_length=MAXLEN, padding=True, return_tensors="pt").to(dev)
            probs += torch.softmax(model(**enc).logits.float(), -1)[:, 1].tolist()
    return np.array(probs)


def main():
    random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)
    units = [json.loads(l) for l in open(os.path.join(ROOT, "data", "synthetic", "units.jsonl"), encoding="utf-8")]
    split = {s: [u for u in units if u["split"] == s] for s in ("train", "val", "test", "unseen")}
    tok = AutoTokenizer.from_pretrained(BASE)
    model = AutoModelForSequenceClassification.from_pretrained(BASE, num_labels=2)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(dev)

    def collate(batch):
        enc = tok([b["text"] for b in batch], truncation=True, max_length=MAXLEN, padding=True, return_tensors="pt")
        enc["labels"] = torch.tensor([b["label"] for b in batch])
        return enc

    dl = DataLoader(split["train"], batch_size=BS, shuffle=True, collate_fn=collate)
    opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.01)
    steps = EPOCHS * len(dl)
    sch = get_linear_schedule_with_warmup(opt, int(0.06 * steps), steps)
    scaler = torch.amp.GradScaler("cuda", enabled=dev == "cuda")
    t0 = time.perf_counter()
    log = []
    for ep in range(EPOCHS):
        model.train()
        tot = 0.0
        for i, b in enumerate(dl):
            b = {k: v.to(dev) for k, v in b.items()}
            with torch.autocast(device_type="cuda", dtype=torch.float16, enabled=dev == "cuda"):
                loss = model(**b).loss
            opt.zero_grad()
            scaler.scale(loss).backward()
            scaler.unscale_(opt)
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            scaler.step(opt); scaler.update(); sch.step()
            tot += loss.item()
        log.append({"epoch": ep + 1, "loss": round(tot / len(dl), 5)})
        print("epoch", ep + 1, "loss", tot / len(dl), flush=True)
    train_s = time.perf_counter() - t0

    def predict(items):
        model.eval()
        probs = []
        with torch.no_grad():
            for i in range(0, len(items), 64):
                enc = tok([u["text"] for u in items[i:i + 64]], truncation=True, max_length=MAXLEN, padding=True,
                          return_tensors="pt").to(dev)
                probs += torch.softmax(model(**enc).logits.float(), -1)[:, 1].tolist()
        return np.array(probs)

    res = {"base": BASE, "epochs": EPOCHS, "batch": BS, "lr": LR, "max_len": MAXLEN, "device": dev,
           "gpu": torch.cuda.get_device_name(0) if dev == "cuda" else None,
           "train_seconds": round(train_s, 1), "log": log}
    for s in ("val", "test", "unseen"):
        y = np.array([u["label"] for u in split[s]])
        t1 = time.perf_counter()
        prob = predict(split[s])
        dt = time.perf_counter() - t1
        res[s] = metrics(y, (prob >= 0.5).astype(int), prob)
        res[s]["ms_per_sample"] = round(1000 * dt / len(y), 3)
        for lang in ("python", "java", "javascript"):
            idx = [i for i, u in enumerate(split[s]) if u["language"] == lang]
            res[s][lang] = metrics(y[idx], (prob[idx] >= 0.5).astype(int), prob[idx])
        print(s, res[s]["f1"], flush=True)
    os.makedirs(OUT, exist_ok=True)
    model.save_pretrained(OUT)
    tok.save_pretrained(OUT)
    with open(os.path.join(ROOT, "results", "codebert_synthetic.json"), "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
