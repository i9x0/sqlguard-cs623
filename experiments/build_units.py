"""Turn the synthetic corpus into sink-level ML units (program slices).

For every sample the static front-end extracts SQL sinks; the unit for the
sample is the sink with the highest static risk (the vulnerable sink in a
vulnerable sample). Samples without any raw-SQL sink (ORM / query-builder
calls) contribute their whole snippet as a safe unit.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from sqlguard.engine import analyze_source  # noqa: E402


def main():
    src = os.path.join(ROOT, "data", "synthetic", "synthetic_dataset.jsonl")
    dst = os.path.join(ROOT, "data", "synthetic", "units.jsonl")
    n = 0
    with open(src, encoding="utf-8") as fi, open(dst, "w", encoding="utf-8") as fo:
        for line in fi:
            r = json.loads(line)
            sites, _ = analyze_source(r["code"], r["language"])
            if sites:
                best = max(sites, key=lambda s: (s.static_score, s.line))
                text, cons, static = best.slice_code, best.construction, best.static_score
                taint = best.taint
            else:
                text, cons, static, taint = r["code"], "none", 0.0, 0
            fo.write(json.dumps({"id": r["id"], "language": r["language"], "pattern": r["pattern"],
                                 "split": r["split"], "label": r["label"], "text": text, "code": r["code"],
                                 "construction": cons, "static_score": static, "taint": taint}) + "\n")
            n += 1
    print("units:", n, "->", dst)


if __name__ == "__main__":
    main()
