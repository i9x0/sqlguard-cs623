"""Check that the PDF, the Word copy and the slides agree with each other and with the results.

Run from the repository root:  python paper/tools/check_deliverables.py
Needs PyMuPDF, python-docx and python-pptx (system Python is fine).
Prints a Markdown section and exits with 1 if any check fails.
"""
import json
import os
import sys

import fitz
from docx import Document
from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = lambda *a: os.path.join(ROOT, *a)  # noqa: E731

pdf = fitz.open(P("paper", "CS623_SQLi_Paper.pdf"))
pdf_text = " ".join(p.get_text() for p in pdf).replace("\n", " ")
word_pdf = fitz.open(P("paper", "CS623_SQLi_Paper_from_Word.pdf"))
doc = Document(P("paper", "CS623_SQLi_Paper.docx"))
word_text = " ".join(p.text for p in doc.paragraphs)
for t in doc.tables:
    for row in t.rows:
        word_text += " " + " ".join(c.text for c in row.cells)
word_text = word_text.replace("​", "")   # zero-width break hints inside long URLs
deck = Presentation(P("paper", "CS623_SQLi_Presentation.pptx"))
slide_text = ""
for s in deck.slides:
    for sh in s.shapes:
        if sh.has_text_frame:
            slide_text += " " + sh.text_frame.text
        if getattr(sh, "has_table", False) and sh.has_table:
            slide_text += " " + " ".join(c.text for r in sh.table.rows for c in r.cells)
        if getattr(sh, "has_chart", False) and sh.has_chart:
            for plot in sh.chart.plots:
                slide_text += " " + " ".join(str(c) for c in plot.categories)
                for ser in plot.series:
                    slide_text += " " + " ".join(f"{v:.3f}" for v in ser.values if v is not None)

cq = json.load(open(P("results", "codeql_eval.json")))
checks = [
    ("PDF has 8-12 pages", 8 <= len(pdf) <= 12, f"{len(pdf)} pages"),
    ("Word copy (rendered by Word) has 8-12 pages", 8 <= len(word_pdf) <= 12, f"{len(word_pdf)} pages"),
    ("Old 'CodeQL was not run' wording absent (PDF / Word)",
     "could not run CodeQL" not in pdf_text and "could not run CodeQL" not in word_text, ""),
    ("CodeQL taint score 0.625 in PDF / Word / slides",
     ".625" in pdf_text and ".625" in word_text and ("0.625" in slide_text or "0.6250" in slide_text), ""),
    ("CodeQL all-rules score 0.108 in PDF / Word / slides",
     ".108" in pdf_text and ".108" in word_text and ("0.108" in slide_text or "0.1078" in slide_text), ""),
    ("CodeQL real-app F1 0.909 in PDF / Word / slides",
     ".909" in pdf_text and ".909" in word_text and ("0.909" in slide_text or "0.9091" in slide_text), ""),
    ("Latest paper sentence present in PDF and Word",
     "Ranked by recall alone" in pdf_text and "Ranked by recall alone" in word_text, ""),
    ("Repository link present in PDF and Word",
     "github.com/i9x0/sqlguard-cs623" in pdf_text.replace(" ", "") and "github.com/i9x0/sqlguard-cs623" in word_text, ""),
    ("Results file agrees (taint 0.625, all 0.1078, apps 0.9091)",
     cq["B"]["codeql_taint_only"]["benchmark_score"] == 0.625 and cq["B"]["codeql"]["benchmark_score"] == 0.1078
     and cq["C"]["codeql"]["f1"] == 0.9091, ""),
    ("No TypeScript claim in slides", "TypeScript" not in slide_text and ".ts files" not in slide_text, ""),
    ("Author name in slides", "Abdullah Alruwaili" in slide_text, f"{len(deck.slides)} slides"),
]
print("| Check | Result | Detail |")
print("|---|---|---|")
for name, ok, detail in checks:
    print(f"| {name} | {'pass' if ok else 'FAIL'} | {detail} |")
sys.exit(0 if all(ok for _, ok, _ in checks) else 1)
