"""Machine-learning component of SQLGuard.

The model scores a *program slice* (the sink statement plus the statements that
build its SQL argument, as produced by the language front-ends).

Two model families are supported:
  * classical: code-token TF-IDF (+ char n-grams) with Logistic Regression /
    Linear SVM / Random Forest  (CPU, sub-millisecond inference);
  * transformer: fine-tuned CodeBERT (microsoft/codebert-base).
"""
from __future__ import annotations

import os
import re
from functools import lru_cache
from typing import List, Optional

PKG_DIR = os.path.dirname(os.path.abspath(__file__))
RESOURCE_DIR = os.path.join(PKG_DIR, "resources")
DEFAULT_MODEL = os.path.join(RESOURCE_DIR, "tfidf_lr.joblib")
CODEBERT_DIR = os.environ.get("SQLGUARD_CODEBERT_DIR",
                              os.path.join(os.path.dirname(os.path.dirname(PKG_DIR)), "models", "codebert-sqli"))

_TOKEN = re.compile(r"""[A-Za-z_$][A-Za-z0-9_$]*|\d+|'''|\"\"\"|\$\{|[{}()\[\];,.]|==|!=|<=|>=|\+=|[-+*/%=<>!&|?:'"`@#]""")
_KEEP = {
    # APIs / keywords that carry meaning; every other identifier is abstracted to ID
    "execute", "executemany", "executescript", "executeQuery", "executeUpdate", "addBatch", "prepareStatement",
    "prepareCall", "createStatement", "query", "raw", "extra", "text", "read_sql", "queryForList",
    "queryForObject", "update", "createQuery", "createNativeQuery", "setParameter", "setString", "setInt",
    "setObject", "all", "get", "run", "exec", "sequelize", "knex", "replacements", "request", "req", "args",
    "form", "GET", "POST", "values", "cookies", "json", "body", "params", "headers", "getParameter",
    "getHeader", "getCookies", "getValue", "getParameterValues", "getQueryString", "input", "argv", "environ",
    "format", "join", "append", "toString", "StringBuilder", "String", "replace", "escape", "int", "float",
    "str", "parseInt", "Integer", "isdigit", "isidentifier", "includes", "contains", "matches", "not", "in",
    "if", "else", "for", "return", "raise", "throw", "new", "await", "const", "let", "var", "def", "f",
    "self", "this", "null", "None", "true", "false", "True", "False", "test", "fetchone", "fetchall", "objects",
    "filter", "where", "select", "Arrays", "asList", "List", "Map", "put", "add", "remove", "valueOf",
    "SELECT", "FROM", "WHERE", "AND", "OR", "ORDER", "BY", "LIKE", "IN", "INSERT", "INTO", "VALUES",
    "UPDATE", "SET", "DELETE", "LIMIT", "UNION", "GROUP", "CALL", "ASC", "DESC", "IS", "NOT", "NULL",
}


def normalize(code: str) -> str:
    """Token stream with user identifiers abstracted (keeps APIs, SQL keywords, punctuation, quotes)."""
    out = []
    for tok in _TOKEN.findall(code):
        if tok[0].isalpha() or tok[0] in "_$":
            if tok in _KEEP or tok.upper() in _KEEP and tok.isupper():
                out.append(tok)
            elif tok.upper() in ("SELECT", "FROM", "WHERE", "AND", "OR", "ORDER", "LIKE", "INSERT", "UPDATE",
                                 "DELETE", "UNION", "VALUES", "LIMIT"):
                out.append(tok.upper())
            else:
                out.append("ID")
        elif tok.isdigit():
            out.append("NUM")
        else:
            out.append(tok)
    return " ".join(out)


def build_classical(kind: str = "lr", seed: int = 623):
    from sklearn.pipeline import Pipeline, FeatureUnion
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.svm import LinearSVC
    from sklearn.calibration import CalibratedClassifierCV
    from sklearn.ensemble import RandomForestClassifier

    feats = FeatureUnion([
        ("tok", TfidfVectorizer(preprocessor=normalize, token_pattern=r"\S+", ngram_range=(1, 3),
                                min_df=2, sublinear_tf=True, lowercase=False)),
        ("chr", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3, sublinear_tf=True,
                                max_features=40000)),
    ])
    if kind == "lr":
        clf = LogisticRegression(C=4.0, max_iter=3000, class_weight="balanced", random_state=seed)
    elif kind == "svm":
        clf = CalibratedClassifierCV(LinearSVC(C=0.5, class_weight="balanced", random_state=seed), cv=3)
    elif kind == "rf":
        clf = RandomForestClassifier(n_estimators=300, min_samples_leaf=1, class_weight="balanced",
                                     n_jobs=-1, random_state=seed)
    else:
        raise ValueError(kind)
    return Pipeline([("features", feats), ("clf", clf)])


class MLScorer:
    """Loads a trained model and scores slices with P(vulnerable)."""

    def __init__(self, kind: str = "tfidf", path: Optional[str] = None, device: Optional[str] = None):
        self.kind = kind
        if kind == "tfidf":
            import joblib
            self.model = joblib.load(path or DEFAULT_MODEL)
        elif kind == "codebert":
            import torch
            from transformers import AutoTokenizer, AutoModelForSequenceClassification
            p = path or CODEBERT_DIR
            self.tok = AutoTokenizer.from_pretrained(p)
            self.model = AutoModelForSequenceClassification.from_pretrained(p)
            self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
            self.model.to(self.device).eval()
        else:
            raise ValueError(kind)

    def score(self, texts: List[str]) -> List[float]:
        if not texts:
            return []
        if self.kind == "tfidf":
            return [float(p) for p in self.model.predict_proba(texts)[:, 1]]
        import torch
        out = []
        with torch.no_grad():
            for i in range(0, len(texts), 32):
                enc = self.tok(texts[i:i + 32], truncation=True, max_length=256, padding=True,
                               return_tensors="pt").to(self.device)
                logits = self.model(**enc).logits
                out += torch.softmax(logits, -1)[:, 1].tolist()
        return out


@lru_cache(maxsize=4)
def get_scorer(kind: str = "tfidf", path: Optional[str] = None) -> Optional[MLScorer]:
    try:
        return MLScorer(kind, path)
    except Exception:
        return None
