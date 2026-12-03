#!/usr/bin/env python
"""Build an editable IEEE-style Word version of the LaTeX paper.

Master copy: ../main.tex + ../sections/*.tex (+ main.aux for labels/citation
numbers, main.bbl for the formatted reference list, main.pdf for the TikZ
architecture figure, figures/*.pdf for the plots).

Usage (system Python, which has python-docx and PyMuPDF):
    python tools/build_docx.py            # build CS623_SQLi_Paper.docx
    python tools/build_docx.py --pdf      # ... and render it to PDF through Word
    python tools/build_docx.py --pdf --png OUTDIR   # ... and rasterize the pages

Re-run after recompiling the LaTeX (pdflatex + bibtex + pdflatex x2) so that
main.aux / main.bbl / main.pdf are current.
"""
import argparse
import copy
import re
import subprocess
import sys
from pathlib import Path

import fitz  # PyMuPDF
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_LINE_SPACING
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import ImageFont

PAPER = Path(__file__).resolve().parent.parent
ASSETS = PAPER / "tools" / "_build"
OUT_DOCX = PAPER / "CS623_SQLi_Paper.docx"
OUT_PDF = PAPER / "CS623_SQLi_Paper_from_Word.pdf"

FONT = "Times New Roman"
MONO = "Courier New"
# IEEE conference (US Letter) geometry, as in the IEEE Word template
MARGIN_LR = 0.625
MARGIN_TOP = 0.75
MARGIN_BOTTOM = 1.0
COL_GAP = 0.25
TEXT_W = 8.5 - 2 * MARGIN_LR          # 7.25 in
COL_W = (TEXT_W - COL_GAP) / 2         # 3.5 in
PARINDENT = Pt(10)                     # IEEEtran \parindent = 1em
CELL_MAR = 0.035                       # table cell side margin (in), ~ \tabcolsep 3.5pt
MATH_HALF_PTS = 19                     # display-math size in half-points (9.5 pt)

NBSP = "\u00a0"
THIN = "\u2009"
ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]


# --------------------------------------------------------------------------
# aux / bbl
# --------------------------------------------------------------------------
def read_group(s, i):
    """s[i] == '{' -> (content, index after the closing brace)."""
    assert s[i] == "{", s[i:i + 30]
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced group: " + s[i:i + 60])


def skip_ws(s, i):
    while i < len(s) and s[i] in " \t\r\n":
        i += 1
    return i


def read_opt(s, i):
    i = skip_ws(s, i)
    if i < len(s) and s[i] == "[":
        j = s.index("]", i)
        return s[i + 1:j], j + 1
    return None, i


def load_aux():
    aux = (PAPER / "main.aux").read_text(encoding="utf-8", errors="replace")
    labels, cites = {}, {}
    for m in re.finditer(r"\\newlabel\{([^}]*)\}\{", aux):
        val, _ = read_group(aux, m.end() - 1)
        num, _ = read_group(val, 0) if val.startswith("{") else (val, 0)
        labels[m.group(1)] = num
    for m in re.finditer(r"\\bibcite\{([^}]*)\}\{([^}]*)\}", aux):
        cites[m.group(1)] = int(m.group(2))
    return labels, cites


LABELS, CITES = load_aux()
USED_CITES = set()


def strip_comments(tex):
    return re.sub(r"(?<!\\)%.*", "", tex)


# --------------------------------------------------------------------------
# inline LaTeX -> runs  [(text, style-dict)]
# --------------------------------------------------------------------------
MATH_SYM = {
    "in": "\u2208", "ge": "\u2265", "geq": "\u2265", "le": "\u2264", "leq": "\u2264",
    "mid": "|", "cdot": "\u00b7", "approx": "\u2248", "times": "\u00d7",
    "mu": "\u03bc", "phi": "\u03c6", "ell": "\u2113", "gets": "\u2190",
    "leftarrow": "\u2190", "rightarrow": "\u2192", "alpha": "\u03b1", "beta": "\u03b2",
    "lambda": "\u03bb", "sigma": "\u03c3", "tau": "\u03c4", "pm": "\u00b1",
    "neq": "\u2260", "infty": "\u221e", "ldots": "\u2026", "dots": "\u2026",
}
BINOPS = set("=<>+-") | {"\u2208", "\u2265", "\u2264", "\u2248", "\u00d7", "\u2190", "|", "\u2260", "\u2192", "\u00b1"}
TEXT_SYM = {"%": "%", "$": "$", "&": "&", "_": "_", "#": "#", "{": "{", "}": "}",
            ",": THIN, " ": " ", ";": " ", "!": "", "-": "", "/": ""}
IGNORE_CMDS = {"footnotesize", "small", "scriptsize", "normalsize", "centering", "relax",
               "BIBentryALTinterwordspacing", "BIBentrySTDinterwordspacing", "newblock",
               "noindent", "arraybackslash", "raggedright", "protect", "sffamily"}


def S(base=None, **kw):
    d = dict(base or {})
    d.update(kw)
    return d


def cite_text(keys):
    nums = []
    for k in keys.split(","):
        k = k.strip()
        if k not in CITES:
            raise KeyError("citation not in main.aux: " + k)
        USED_CITES.add(k)
        nums.append(CITES[k])
    nums = sorted(set(nums))
    # cite.sty: sort and compress runs of >= 3 consecutive numbers
    parts, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            parts.append("[%d]\u2013[%d]" % (nums[i], nums[j]))
        else:
            parts.extend("[%d]" % n for n in nums[i:j + 1])
        i = j + 1
    return ", ".join(parts)


def inline(s, st=None, out=None, math=False):
    """Convert a LaTeX fragment into a list of (text, style) runs."""
    st = dict(st or {})
    out = [] if out is None else out
    mono = st.get("mono")

    def emit(t, style=None):
        if t:
            out.append((t, dict(st if style is None else style)))

    def prev_math_char():
        for t, sty in reversed(out):
            if not sty.get("_m"):
                return None
            t2 = t.rstrip()
            if t2:
                return t2[-1]
        return None

    def emit_math_op(sym):
        p = prev_math_char()
        mst = S(st, _m=True, i=False)
        if sym in "+-" or sym == "\u2212":
            last = out[-1][1] if out else {}
            script_start = (st.get("sup") or st.get("sub")) and not (last.get("sup") or last.get("sub"))
            if p is None or p in "([{,=\u2190<>" or script_start:
                emit("\u2212" if sym in "-\u2212" else sym, mst)
                return
            sym = "\u2212" if sym == "-" else sym
        emit(" " + sym + " ", mst)

    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)\*?", s[i:])
            if not m:
                ch = s[i + 1] if i + 1 < len(s) else ""
                i += 2
                if ch == "\\":
                    _, i = read_opt(s, i)
                    emit("\n")
                elif math and ch in "{}":
                    emit(ch, S(st, _m=True, i=False))
                elif ch in TEXT_SYM:
                    emit(TEXT_SYM[ch], S(st, _m=math) if math else None)
                else:
                    emit(ch)
                continue
            name = m.group(1)
            i += m.end()
            if name in ("textbf", "emph", "textit", "texttt", "textsc", "textrm", "text", "mathrm", "textsf", "url", "mbox"):
                i = skip_ws(s, i)
                arg, i = read_group(s, i)
                if name == "textbf":
                    inline(arg, S(st, b=True), out, math)
                elif name in ("emph", "textit"):
                    inline(arg, S(st, i=not st.get("i")), out, math)
                elif name == "texttt":
                    inline(arg, S(st, mono=True), out, math)
                elif name == "textsc":
                    inline(arg, S(st, sc=True), out, math)
                elif name in ("text", "mathrm", "textrm", "mbox", "textsf"):
                    inline(arg, S(st, i=False, _m=False, _txt=math), out, False)
                elif name == "url":
                    u = arg.replace("\\_", "_").replace("\\%", "%")
                    emit(u, S(st, url=u))
            elif name == "cite":
                i = skip_ws(s, i)
                arg, i = read_group(s, i)
                emit(cite_text(arg), S(st, _m=False, i=False) if math else None)
            elif name == "footnote":
                # Word copy: the footnote text goes inline in parentheses
                i = skip_ws(s, i)
                arg, i = read_group(s, i)
                emit(" (")
                inline(arg, st, out, math)
                emit(")")
            elif name in ("ref", "eqref"):
                i = skip_ws(s, i)
                arg, i = read_group(s, i)
                if arg not in LABELS:
                    raise KeyError("label not in main.aux: " + arg)
                emit(LABELS[arg] if name == "ref" else "(%s)" % LABELS[arg])
            elif name in ("label", "hspace", "vspace", "setlength"):
                i = skip_ws(s, i)
                _, i = read_group(s, i)
                if name == "setlength":
                    _, i = read_group(s, skip_ws(s, i))
            elif name == "hskip":
                j = s.find("\\relax", i)
                i = j + len("\\relax") if j >= 0 else i
                emit(" ")
            elif name == "Return":
                emit("return ", S(st, b=True, i=False, _m=False))
                i = skip_ws(s, i)
            elif name == "LaTeX":
                emit("LaTeX")
            elif name in IGNORE_CMDS:
                i = skip_ws(s, i) if name != "relax" else i
            elif name in MATH_SYM:
                sym = MATH_SYM[name]
                if sym in BINOPS and math:
                    emit_math_op(sym)
                else:
                    greek = name in ("mu", "phi", "alpha", "beta", "lambda", "sigma", "tau", "ell")
                    emit(sym, S(st, _m=True, i=greek and math))
                if not math:
                    i = skip_ws(s, i)
            else:
                raise ValueError("unsupported LaTeX command \\%s near: %r" % (name, s[max(0, i - 40):i + 20]))
            continue
        if c == "{":
            arg, i = read_group(s, i)
            inline(arg, st, out, math)
            continue
        if c == "}":
            i += 1
            continue
        if c == "$" and not math:
            j = i + 1
            while j < len(s) and not (s[j] == "$" and s[j - 1] != "\\"):
                j += 1
            inline(s[i + 1:j], S(st, _m=True), out, True)
            i = j + 1
            continue
        if math:
            if c in " \t\r\n":
                i += 1
                continue
            if c in "^_":
                i += 1
                if s[i] == "{":
                    arg, i = read_group(s, i)
                else:
                    arg, i = s[i], i + 1
                inline(arg, S(st, sup=(c == "^"), sub=(c == "_")), out, True)
                continue
            if c in "=<>+-":
                emit_math_op(c)
            elif c == ",":
                emit("," + THIN, S(st, _m=True, i=False))
            elif c.isalpha():
                emit(c, S(st, _m=True, i=True))
            else:
                emit(c, S(st, _m=True, i=False))
            i += 1
            continue
        if c == "~":
            emit(NBSP)
            i += 1
            continue
        if c in " \t\r\n":
            j = i
            while j < len(s) and s[j] in " \t\r\n":
                j += 1
            emit(" ")
            i = j
            continue
        if not mono:
            if s.startswith("---", i):
                emit("\u2014"); i += 3; continue
            if s.startswith("--", i):
                emit("\u2013"); i += 2; continue
            if s.startswith("``", i):
                emit("\u201c"); i += 2; continue
            if s.startswith("''", i):
                emit("\u201d"); i += 2; continue
            if c == "`":
                emit("\u2018"); i += 1; continue
            if c == "'":
                emit("\u2019"); i += 1; continue
        emit(c)
        i += 1
    return out


def clean_runs(runs):
    """Merge equal-style neighbours, collapse double spaces, trim ends."""
    merged = []
    for t, st in runs:
        st = {k: v for k, v in st.items() if v and k not in ("_m",)} | ({"_m": True} if st.get("_m") else {})
        if merged and merged[-1][1] == st and "url" not in st:
            merged[-1] = (merged[-1][0] + t, st)
        else:
            merged.append((t, st))
    res, prev_space = [], True
    for t, st in merged:
        if not st.get("mono"):
            t = re.sub(r" {2,}", " ", t)
            t = re.sub(r" ?\n ?", "\n", t)
            if prev_space and t.startswith(" "):
                t = t[1:]
        if t:
            res.append((t, st))
            prev_space = t.endswith((" ", "\n"))
    while res and res[-1][0].endswith(" ") and not res[-1][1].get("mono"):
        t = res[-1][0].rstrip(" ")
        res[-1] = (t, res[-1][1])
        if not t:
            res.pop()
    return res


def R(s, st=None):
    return clean_runs(inline(s, st))


# --------------------------------------------------------------------------
# docx helpers
# --------------------------------------------------------------------------
def set_rfonts(el_rpr, name):
    rf = el_rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        el_rpr.insert(0, rf)
    for a in list(rf.attrib):
        if a.endswith("Theme"):
            del rf.attrib[a]
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), name)


def fmt_run(run, size, st=None, font=FONT):
    st = st or {}
    mono = st.get("mono")
    run.font.size = Pt(size - 1 if mono else size)
    set_rfonts(run._r.get_or_add_rPr(), MONO if mono else font)
    if st.get("b"):
        run.font.bold = True
    if st.get("i"):
        run.font.italic = True
    if st.get("sc"):
        run.font.small_caps = True
    if st.get("sub"):
        run.font.subscript = True
    if st.get("sup"):
        run.font.superscript = True
    if mono:
        # "Do not check spelling or grammar" (noProof) + no-proofing language:
        # Word then neither spell-checks nor auto-hyphenates code
        rpr = run._r.get_or_add_rPr()
        sz = rpr.find(qn("w:sz"))
        np_ = OxmlElement("w:noProof")
        if sz is not None:
            sz.addprevious(np_)
        else:
            rpr.append(np_)
        lang = OxmlElement("w:lang")
        lang.set(qn("w:val"), "zxx")
        lang.set(qn("w:eastAsia"), "zxx")
        lang.set(qn("w:bidi"), "zxx")
        rpr.append(lang)


def add_hyperlink(par, text, url, size, st):
    part = par.part
    rid = part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    h.append(r)
    par._p.append(h)
    from docx.text.run import Run
    run = Run(r, par)
    # allow line breaks inside long URLs (like url.sty's \UrlBreaks)
    shown = re.sub(r"([/\-._=?&])", "\\1\u200b", text)
    run.text = shown
    fmt_run(run, size, {k: v for k, v in st.items() if k != "url"})
    return run


def add_runs(par, runs, size=10):
    for t, st in runs:
        if st.get("url"):
            add_hyperlink(par, t, st["url"], size, st)
            continue
        pieces = t.split("\n")
        for k, piece in enumerate(pieces):
            if k:
                par.add_run().add_break()
            if piece:
                fmt_run(par.add_run(piece), size, st)


def pfmt(par, align=None, indent=None, before=0, after=0, keep=False, left=None, hanging=None):
    pf = par.paragraph_format
    if align is not None:
        par.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.first_line_indent = indent
    if left is not None:
        pf.left_indent = left
    if hanging is not None:
        pf.first_line_indent = -hanging
    if keep:
        pf.keep_with_next = True
    return par


def border_el(tag, sz, color="000000"):
    e = OxmlElement(tag)
    if sz:
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color)
    else:
        e.set(qn("w:val"), "nil")
    return e


def cell_borders(cell, **sides):
    tcPr = cell._tc.get_or_add_tcPr()
    b = tcPr.find(qn("w:tcBorders"))
    if b is None:
        b = OxmlElement("w:tcBorders")
        # tcBorders must follow tcW/gridSpan/vMerge and precede shd/noWrap/tcMar/vAlign
        anchor = None
        for tag in ("w:shd", "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText", "w:vAlign", "w:hideMark"):
            anchor = tcPr.find(qn(tag))
            if anchor is not None:
                break
        if anchor is not None:
            anchor.addprevious(b)
        else:
            tcPr.append(b)
    for side in ("top", "left", "bottom", "right"):
        if side in sides:
            old = b.find(qn("w:" + side))
            if old is not None:
                b.remove(old)
    for side in ("top", "left", "bottom", "right"):
        if side in sides:
            el = border_el("w:" + side, sides[side])
            # keep schema order top,left,bottom,right
            order = ["top", "left", "bottom", "right"]
            placed = False
            for later in order[order.index(side) + 1:]:
                lt = b.find(qn("w:" + later))
                if lt is not None:
                    lt.addprevious(el)
                    placed = True
                    break
            if not placed:
                b.append(el)


def table_props(table, width_in, col_widths_in, borders=None, cell_mar_in=None, center=True):
    cell_mar_in = CELL_MAR if cell_mar_in is None else cell_mar_in
    tbl = table._tbl
    tblPr = tbl.tblPr
    for tag in ("w:tblStyle",):
        e = tblPr.find(qn(tag))
        if e is not None:
            tblPr.remove(e)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(round(width_in * 1440))))
    tblW.set(qn("w:type"), "dxa")
    if center:
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
    b = OxmlElement("w:tblBorders")
    borders = borders or {}
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b.append(border_el("w:" + side, borders.get(side, 0)))
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    # schema order: ... tblW, jc, tblCellSpacing, tblInd, tblBorders, shd, tblLayout, tblCellMar, tblLook
    jc = tblPr.find(qn("w:jc"))
    (jc if jc is not None else tblW).addnext(b)
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    b.addnext(lay)
    mar = OxmlElement("w:tblCellMar")
    for side, v in (("top", 0), ("left", cell_mar_in), ("bottom", 0), ("right", cell_mar_in)):
        e = OxmlElement("w:" + side)
        e.set(qn("w:w"), str(int(round(v * 1440))))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    lay.addnext(mar)
    grid = tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), col_widths_in):
        gc.set(qn("w:w"), str(int(round(w * 1440))))
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        trPr.append(cs)
        for k, cell in enumerate(row.cells):
            pass
    for row in tbl.tr_lst:
        k = 0
        for tc in row.tc_lst:
            span = tc.grid_span
            tc.width = Inches(sum(col_widths_in[k:k + span]))
            k += span


def cell_par(cell):
    p = cell.paragraphs[0]
    pfmt(p, before=0, after=0)
    p.paragraph_format.line_spacing = 1.0
    return p


# --------------------------------------------------------------------------
# sections (Word) helpers
# --------------------------------------------------------------------------
def make_sectpr(cols, first=False):
    sp = OxmlElement("w:sectPr")
    if not first:
        t = OxmlElement("w:type")
        t.set(qn("w:val"), "continuous")
        sp.append(t)
    sz = OxmlElement("w:pgSz")
    sz.set(qn("w:w"), "12240")
    sz.set(qn("w:h"), "15840")
    sp.append(sz)
    mg = OxmlElement("w:pgMar")
    for k, v in (("top", MARGIN_TOP), ("right", MARGIN_LR), ("bottom", MARGIN_BOTTOM), ("left", MARGIN_LR),
                 ("header", 0.5), ("footer", 0.5), ("gutter", 0)):
        mg.set(qn("w:" + k), str(int(round(v * 1440))))
    sp.append(mg)
    c = OxmlElement("w:cols")
    c.set(qn("w:num"), str(cols))
    c.set(qn("w:space"), str(int(round(COL_GAP * 1440))))
    sp.append(c)
    return sp


class Builder:
    def __init__(self):
        self.doc = Document()
        self.cols = 1
        self.n_sections = 0
        self.setup_styles()
        body = self.doc.element.body
        for p in list(body):
            if p.tag == qn("w:p"):
                body.remove(p)

    # ---- styles -----------------------------------------------------------
    def setup_styles(self):
        doc = self.doc
        styles = doc.styles.element
        rpr_default = styles.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
        set_rfonts(rpr_default, FONT)
        lang = rpr_default.find(qn("w:lang"))
        if lang is None:
            lang = OxmlElement("w:lang")
            rpr_default.append(lang)
        lang.set(qn("w:val"), "en-US")
        lang.set(qn("w:eastAsia"), "en-US")
        lang.set(qn("w:bidi"), "ar-SA")
        normal = doc.styles["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(10)
        set_rfonts(normal.element.get_or_add_rPr(), FONT)
        pf = normal.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = 1.0
        pf.widow_control = True
        for name, size, sc, ital, align, before, after in (
                ("Heading 1", 10, True, False, WD_ALIGN_PARAGRAPH.CENTER, 10, 5),
                ("Heading 2", 10, False, True, WD_ALIGN_PARAGRAPH.LEFT, 6, 3)):
            hs = doc.styles[name]
            hs.font.name = FONT
            hs.font.size = Pt(size)
            hs.font.bold = False
            hs.font.italic = ital
            hs.font.small_caps = sc
            hs.font.color.rgb = RGBColor(0, 0, 0)
            rpr = hs.element.get_or_add_rPr()
            set_rfonts(rpr, FONT)
            col = rpr.find(qn("w:color"))
            for a in list(col.attrib):
                if "theme" in a.lower():
                    del col.attrib[a]
            hp = hs.paragraph_format
            hp.alignment = align
            hp.space_before = Pt(before)
            hp.space_after = Pt(after)
            hp.keep_with_next = True
            hp.line_spacing = 1.0
            hp.first_line_indent = Pt(0)
        # auto hyphenation (LaTeX hyphenates; justified narrow columns need it)
        settings = doc.settings.element
        zoom = settings.find(qn("w:zoom"))  # python-docx template omits the required w:percent
        if zoom is not None and zoom.get(qn("w:percent")) is None:
            zoom.set(qn("w:percent"), "100")
        ah = OxmlElement("w:autoHyphenation")
        anchor = settings.find(qn("w:defaultTabStop"))
        if anchor is not None:
            anchor.addnext(ah)
        else:
            settings.insert(0, ah)
        dnh = OxmlElement("w:doNotHyphenateCaps")
        ah.addnext(dnh)
        cp = doc.core_properties
        cp.author = "Abdullah Alruwaili"
        cp.comments = "Generated from the LaTeX master by tools/build_docx.py"

    # ---- section switching -----------------------------------------------
    def last_par(self):
        body = self.doc.element.body
        last = [e for e in body if e.tag in (qn("w:p"), qn("w:tbl"))][-1]
        if last.tag != qn("w:p"):
            p = self.spacer(2)
            return p._p
        return last

    def end_section(self):
        # The break goes into its own tiny empty paragraph: Word justifies the last
        # line of a paragraph that carries a section break, which looks wrong.
        p = self.spacer(1)._p
        pPr = p.get_or_add_pPr()
        pPr.append(make_sectpr(self.cols, first=(self.n_sections == 0)))
        self.n_sections += 1

    def set_cols(self, n):
        if n != self.cols:
            self.end_section()
            self.cols = n

    def finish(self):
        body = self.doc.element.body
        sp = body.find(qn("w:sectPr"))
        if sp is not None:
            body.remove(sp)
        # a final continuous break balances the two columns on the last page (as IEEEtran does)
        self.end_section()
        body.append(make_sectpr(self.cols, first=(self.n_sections == 0)))

    # ---- basic blocks -----------------------------------------------------
    def par(self, runs, size=10, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=PARINDENT, **kw):
        p = self.doc.add_paragraph()
        pfmt(p, align=align, indent=indent, **kw)
        add_runs(p, runs, size)
        return p

    def spacer(self, pts=4):
        p = self.doc.add_paragraph()
        pfmt(p, before=0, after=0)
        p.paragraph_format.line_spacing = Pt(pts)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        r = p.add_run("")
        r.font.size = Pt(1)
        return p

    def heading(self, level, text_runs):
        p = self.doc.add_paragraph(style="Heading %d" % level)
        add_runs(p, text_runs, 10)
        for r in p.runs:  # style carries the look
            for tag in ("w:sz", "w:szCs"):
                e = r._r.rPr.find(qn(tag)) if r._r.rPr is not None else None
        return p

    def picture(self, png, width_in, before=6, after=3):
        p = self.doc.add_paragraph()
        pfmt(p, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0), before=before, after=after, keep=True)
        p.add_run().add_picture(str(png), width=Inches(width_in))
        return p


# --------------------------------------------------------------------------
# figures
# --------------------------------------------------------------------------
def rasterize_pdf(pdf, png, dpi=300, clip=None, page=0):
    d = fitz.open(str(pdf))
    pix = d[page].get_pixmap(dpi=dpi, clip=clip, alpha=False)
    pix.save(str(png))
    return d[page].rect if clip is None else clip


def crop_tikz_figure(caption_phrase, png, dpi=300):
    """Crop the TikZ architecture figure out of main.pdf (sans-serif text + its drawings)."""
    d = fitz.open(str(PAPER / "main.pdf"))
    for pno in range(len(d)):
        page = d[pno]
        hits = page.search_for(caption_phrase)
        if hits:
            break
    else:
        raise RuntimeError("figure caption not found in main.pdf: " + caption_phrase)
    cap_top = min(h.y0 for h in hits)
    sans = fitz.Rect()
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                r = fitz.Rect(s["bbox"])
                if "San" in s["font"] and r.y1 < cap_top:
                    sans |= r
    band_top = sans.y0 - 8
    region = fitz.Rect(sans)
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.y0 >= band_top and r.y1 <= cap_top:
            region |= r
    # math glyphs (CM fonts) inside the figure band
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                r = fitz.Rect(s["bbox"])
                if r.y0 >= band_top and r.y1 <= cap_top and s["font"].startswith("CM"):
                    region |= r
    region = fitz.Rect(region.x0 - 3, region.y0 - 3, region.x1 + 3, region.y1 + 3)
    pix = page.get_pixmap(dpi=dpi, clip=region, alpha=False)
    pix.save(str(png))
    return region


# --------------------------------------------------------------------------
# LaTeX block structure
# --------------------------------------------------------------------------
def load_tex(name):
    tex = strip_comments((PAPER / "sections" / (name + ".tex")).read_text(encoding="utf-8"))

    def repl(m):
        return strip_comments((PAPER / (m.group(1) + ".tex")).read_text(encoding="utf-8"))
    return re.sub(r"\\input\{([^}]*)\}", repl, tex)


def blocks(tex):
    """Yield ('section'|'subsection', title) / ('env', name, body, opt) / ('para', text, noindent)."""
    pat = re.compile(r"\\(section|subsection)\*?\{|\\begin\{([A-Za-z]+\*?)\}")
    pos = 0
    noindent_next = False
    while True:
        m = pat.search(tex, pos)
        chunk = tex[pos:m.start() if m else len(tex)]
        paras = re.split(r"\n\s*\n", chunk)
        for k, ptxt in enumerate(paras):
            if ptxt.strip():
                yield ("para", ptxt.strip(), noindent_next and k == 0 and not re.match(r"[ \t]*\n[ \t]*\n", chunk))
        noindent_next = False
        if not m:
            break
        if m.group(1):
            title, i = read_group(tex, m.end() - 1)
            i = skip_ws(tex, i)
            if tex.startswith("\\label", i):
                _, i = read_group(tex, i + len("\\label"))
            yield (m.group(1), title)
            pos = i
        else:
            env = m.group(2)
            endtag = "\\end{%s}" % env
            j = tex.index(endtag, m.end())
            body = tex[m.end():j]
            opt, k = read_opt(body, 0) if env in ("enumerate", "itemize", "table", "table*", "figure", "figure*", "algorithm") else (None, 0)
            yield ("env", env, body[k:], opt)
            pos = j + len(endtag)
            if env == "equation":
                noindent_next = True


# ---- tables ----------------------------------------------------------------
def parse_colspec(spec):
    cols, i = [], 0
    while i < len(spec):
        c = spec[i]
        if c in "@>":
            _, i = read_group(spec, i + 1)
            continue
        if c in "lcr":
            cols.append((c, None))
        elif c == "p":
            w, i = read_group(spec, i + 1)
            cols.append(("p", w))
            continue
        i += 1
    return cols


def to_inches(w):
    m = re.match(r"([\d.]+)\s*(cm|mm|in|pt)", w)
    v, u = float(m.group(1)), m.group(2)
    return v / {"cm": 2.54, "mm": 25.4, "in": 1, "pt": 72.27}[u]


def split_top(s, sep):
    parts, depth, cur, i = [], 0, "", 0
    while i < len(s):
        if s[i] == "\\" and sep != "\\\\":
            cur += s[i:i + 2]
            i += 2
            continue
        if sep == "\\\\" and s.startswith("\\\\", i) and depth == 0:
            parts.append(cur)
            cur = ""
            i += 2
            continue
        if sep == "\\\\" and s[i] == "\\":
            cur += s[i:i + 2]
            i += 2
            continue
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
        if s[i] == sep and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += s[i]
        i += 1
    parts.append(cur)
    return parts


def parse_table(body):
    cap_i = body.index("\\caption")
    caption, _ = read_group(body, skip_ws(body, cap_i + len("\\caption")))
    lab = re.search(r"\\label\{([^}]*)\}", body).group(1)
    tb = body.index("\\begin{tabular}")
    spec, k = read_group(body, tb + len("\\begin{tabular}"))
    te = body.index("\\end{tabular}")
    inner = body[k:te]
    note = body[te + len("\\end{tabular}"):].strip()
    note = re.sub(r"^\\\\(\[[^\]]*\])?", "", note).strip()
    cols = parse_colspec(spec)
    rows, mid_before, cmid_after = [], set(), {}
    for seg in split_top(inner, "\\\\"):
        seg = seg.strip()
        while True:
            m = re.match(r"\\(toprule|midrule|bottomrule|hline)\s*", seg)
            if m:
                if m.group(1) in ("midrule", "hline") and rows:
                    mid_before.add(len(rows))
                seg = seg[m.end():]
                continue
            m = re.match(r"\\cmidrule(\([a-z]*\))?\{(\d+)-(\d+)\}\s*", seg)
            if m:
                cmid_after.setdefault(len(rows) - 1, []).append((int(m.group(2)), int(m.group(3))))
                seg = seg[m.end():]
                continue
            break
        if not seg.strip():
            continue
        cells = []
        for c in split_top(seg, "&"):
            c = c.strip()
            m = re.match(r"\\multicolumn\{(\d+)\}\{([^}]*)\}", c)
            if m:
                content, _ = read_group(c, m.end())
                cells.append((int(m.group(1)), m.group(2).strip("|@{}") or "c", content))
            else:
                cells.append((1, None, c))
        rows.append(cells)
    return dict(caption=caption, label=lab, cols=cols, rows=rows, mid=mid_before, cmid=cmid_after, note=note)


_FONTS = {}


def text_width_pt(runs, size):
    w = 0.0
    for t, st in runs:
        key = ("cour" if st.get("mono") else "times") + ("bd" if st.get("b") else "") + ("i" if st.get("i") and not st.get("b") else "")
        key = {"timesbdi": "timesbi"}.get(key, key)
        sz = size - 1 if st.get("mono") else size
        f = _FONTS.get((key, sz))
        if f is None:
            fname = {"times": "times.ttf", "timesbd": "timesbd.ttf", "timesi": "timesi.ttf", "timesbi": "timesbi.ttf",
                     "cour": "cour.ttf", "courbd": "courbd.ttf", "couri": "couri.ttf"}.get(key, "times.ttf")
            f = _FONTS[(key, sz)] = ImageFont.truetype("C:/Windows/Fonts/" + fname, sz * 20)
        w += f.getlength(t) / 20.0
    return w


# ---- OMML ---------------------------------------------------------------------
M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"


def m_el(tag, **attrs):
    e = OxmlElement("m:" + tag)
    for k, v in attrs.items():
        e.set(qn("m:" + k), v)
    return e


def m_runs(parent, runs):
    for t, st in runs:
        if st.get("_txt") or (not st.get("_m") and not st.get("sub") and not st.get("sup")):
            txt, normal = t, True
        else:
            txt, normal = t.replace(" ", "").replace(THIN, ""), False
        if not txt:
            continue
        r = m_el("r")
        if normal:
            rp = m_el("rPr")
            rp.append(m_el("nor"))
            r.append(rp)
        elif not st.get("i") and not (len(txt) == 1 and txt.isalpha()):
            rp = m_el("rPr")
            rp.append(m_el("sty", val="p"))
            r.append(rp)
        w_rpr = OxmlElement("w:rPr")
        f = OxmlElement("w:rFonts")
        fn = FONT if normal else "Cambria Math"
        for a in ("w:ascii", "w:hAnsi", "w:cs"):
            f.set(qn(a), fn)
        w_rpr.append(f)
        for tag in ("w:sz", "w:szCs"):  # Cambria Math runs wide; 9.5pt keeps Eq. (1) inside the column
            e = OxmlElement(tag)
            e.set(qn("w:val"), str(MATH_HALF_PTS))
            w_rpr.append(e)
        r.append(w_rpr)
        mt = m_el("t")
        mt.text = txt
        mt.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        r.append(mt)
        parent.append(r)


def omml_cases(lhs_runs, rows):
    om = m_el("oMath")
    m_runs(om, lhs_runs)
    dl = m_el("d")
    dpr = m_el("dPr")
    dpr.append(m_el("begChr", val="{"))
    dpr.append(m_el("endChr", val=""))
    dl.append(dpr)
    e = m_el("e")
    mat = m_el("m")
    mpr = m_el("mPr")
    mpr.append(m_el("baseJc", val="center"))
    mpr.append(m_el("cGpRule", val="3"))
    mpr.append(m_el("cGp", val="120"))
    mcs = m_el("mcs")
    mc = m_el("mc")
    mcpr = m_el("mcPr")
    mcpr.append(m_el("count", val=str(len(rows[0]))))
    mcpr.append(m_el("mcJc", val="left"))
    mc.append(mcpr)
    mcs.append(mc)
    mpr.append(mcs)
    mat.append(mpr)
    for row in rows:
        mr = m_el("mr")
        for cell in row:
            ce = m_el("e")
            m_runs(ce, cell)
            mr.append(ce)
        mat.append(mr)
    e.append(mat)
    dl.append(e)
    om.append(dl)
    return om


# --------------------------------------------------------------------------
# main conversion
# --------------------------------------------------------------------------
def build():
    ASSETS.mkdir(parents=True, exist_ok=True)
    B = Builder()
    doc = B.doc
    main = strip_comments((PAPER / "main.tex").read_text(encoding="utf-8"))

    # ---- title & author (single column) -------------------------------------
    t_i = main.index("\\title")
    title, _ = read_group(main, skip_ws(main, t_i + len("\\title")))
    p = B.par(R(title), size=24, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0), after=12)
    p.paragraph_format.line_spacing = 1.0
    a_i = main.index("\\author")
    author, _ = read_group(main, skip_ws(main, a_i + len("\\author")))
    nm = author.index("\\IEEEauthorblockN")
    name, _ = read_group(author, skip_ws(author, nm + len("\\IEEEauthorblockN")))
    B.par(R(name), size=11, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0), after=1)
    am = author.index("\\IEEEauthorblockA")
    aff, _ = read_group(author, skip_ws(author, am + len("\\IEEEauthorblockA")))
    lines = [l for l in re.split(r"\\\\", aff) if l.strip()]
    for k, l in enumerate(lines):
        B.par(R(l.strip()), size=10, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0),
              after=(14 if k == len(lines) - 1 else 0))
    B.set_cols(2)

    counters = {"section": 0, "subsection": 0}
    fig_png = {}
    float_no = {"table": 0, "figure": 0}

    def caption_runs(text):
        return R(text)

    def emit_table(tb, wide):
        width = TEXT_W if wide else COL_W
        ncols = len(tb["cols"])
        rows = tb["rows"]
        size = 8
        # caption above (IEEE): "TABLE I" + small-caps caption
        num = LABELS[tb["label"]]
        cap1 = B.par([("TABLE " + num, {})], size=8, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0),
                     before=8, after=0, keep=True)
        cap2 = B.par(R(tb["caption"], {"sc": True}), size=8, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0),
                     before=0, after=4, keep=True)
        # column widths
        if all(c[0] == "p" for c in tb["cols"]):
            ws = [to_inches(c[1]) for c in tb["cols"]]
            tot = sum(ws)
            widths = [w / tot * width for w in ws]
        else:
            nat = [0.0] * ncols
            for row in rows:
                k = 0
                for span, _, content in row:
                    if span == 1:
                        nat[k] = max(nat[k], text_width_pt(R(content), size))
                    k += span
            pad = 2 * CELL_MAR * 72 + 3
            widths = [(w + pad) / 72 for w in nat]
            # spanned header cells (\multicolumn) must fit too
            for row in rows:
                k = 0
                for span, _, content in row:
                    if span > 1:
                        need = (text_width_pt(R(content), size) + pad) / 72
                        have = sum(widths[k:k + span])
                        if need > have:
                            for c in range(k, k + span):
                                widths[c] += (need - have) / span
                    k += span
            if sum(widths) > width:
                excess = sum(widths) - width
                widths[0] = max(0.6, widths[0] - excess)
                if sum(widths) > width:
                    f = width / sum(widths)
                    widths = [w * f for w in widths]
        table = doc.add_table(rows=len(rows), cols=ncols)
        table_props(table, sum(widths), widths, borders={"top": 8, "bottom": 8})
        for r_i, row in enumerate(rows):
            k = 0
            for span, align, content in row:
                cell = table.cell(r_i, k)
                if span > 1:
                    cell = cell.merge(table.cell(r_i, k + span - 1))
                cp = cell_par(cell)
                colalign = align or tb["cols"][k][0]
                cp.alignment = {"l": WD_ALIGN_PARAGRAPH.LEFT, "p": WD_ALIGN_PARAGRAPH.LEFT,
                                "c": WD_ALIGN_PARAGRAPH.CENTER, "r": WD_ALIGN_PARAGRAPH.RIGHT}[colalign]
                add_runs(cp, R(content), size)
                if r_i < len(rows) - 1 or tb["note"]:
                    cp.paragraph_format.keep_with_next = True
                k += span
        # booktabs rules
        header_end = min(tb["mid"]) if tb["mid"] else 1
        for r_i in tb["mid"]:
            for cell in table.rows[r_i].cells:
                cell_borders(cell, top=4)
        for r_i, spans in tb["cmid"].items():
            for a, b in spans:
                for c in range(a - 1, b):
                    cell_borders(table.cell(r_i, c), bottom=4)
        for r_i, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            if r_i < header_end:
                trPr.append(OxmlElement("w:tblHeader"))
        # pad rows a little (booktabs \aboverulesep / \belowrulesep)
        for r_i, row in enumerate(table.rows):
            for cell in row.cells:
                pp = cell.paragraphs[0].paragraph_format
                pp.space_before = Pt(1.5 if r_i in tb["mid"] or r_i == 0 else 0.5)
                pp.space_after = Pt(1.5 if (r_i + 1) in tb["mid"] or r_i == len(rows) - 1 else 0.5)
        if tb["note"]:
            note = re.sub(r"^\\scriptsize\s*", "", tb["note"])
            B.par(R(note), size=7, align=WD_ALIGN_PARAGRAPH.CENTER, indent=Pt(0), before=2, after=8)
        else:
            B.spacer(8)

    def emit_figure(body, wide):
        num = None
        lab = re.search(r"\\label\{([^}]*)\}", body).group(1)
        num = LABELS[lab]
        cap_i = body.index("\\caption")
        caption, _ = read_group(body, skip_ws(body, cap_i + len("\\caption")))
        if "\\includegraphics" in body:
            # a figure may hold several images (e.g. two stacked screenshots)
            gi = body.index("\\includegraphics")
            while gi != -1:
                opt, k = read_opt(body, gi + len("\\includegraphics"))
                path, end = read_group(body, skip_ws(body, k))
                if path.lower().endswith((".png", ".jpg", ".jpeg")):
                    png = PAPER / path
                else:
                    pdf = PAPER / (path if path.endswith(".pdf") else path + ".pdf")
                    png = ASSETS / (Path(path).stem + ".png")
                    rasterize_pdf(pdf, png)
                frac = 1.0
                m = re.search(r"width=([\d.]*)\\(columnwidth|textwidth|linewidth)", opt or "")
                if m:
                    frac = float(m.group(1) or 1)
                    base = TEXT_W if m.group(2) == "textwidth" else (COL_W if not wide else TEXT_W)
                else:
                    base = TEXT_W if wide else COL_W
                B.picture(png, frac * base, after=1)
                gi = body.find("\\includegraphics", end)
        else:  # TikZ: crop from compiled PDF
            png = ASSETS / ("fig_%s_tikz.png" % num)
            first_words = re.sub(r"[{}\\]", "", caption).split(".")[0]
            region = crop_tikz_figure(first_words, png)
            width = min(region.width / 72.0, TEXT_W)
            B.picture(png, width)
        cap = [("Fig. %s." % num, {}), ("\u2002", {})] + R(caption)
        B.par(cap, size=8, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=Pt(0), before=0, after=10)

    def emit_algorithm(body):
        lab = re.search(r"\\label\{([^}]*)\}", body).group(1)
        num = LABELS[lab]
        cap_i = body.index("\\caption")
        caption, _ = read_group(body, skip_ws(body, cap_i + len("\\caption")))
        a0 = body.index("\\begin{algorithmic}")
        _, k = read_opt(body, a0 + len("\\begin{algorithmic}"))
        alg = body[k:body.index("\\end{algorithmic}")]
        table = doc.add_table(rows=2, cols=1)
        inner_w = COL_W
        table_props(table, inner_w, [inner_w], borders={"top": 8, "bottom": 8, "left": 4, "right": 4},
                    cell_mar_in=0.06, center=True)
        cell_borders(table.cell(0, 0), bottom=4)
        cp = cell_par(table.cell(0, 0))
        cp.paragraph_format.space_before = Pt(1.5)
        cp.paragraph_format.space_after = Pt(1.5)
        cp.paragraph_format.keep_with_next = True
        add_runs(cp, [("Algorithm %s" % num, {"b": True}), (" ", {})] + R(caption), 9.5)
        cell = table.cell(1, 0)
        size = 9
        num_tab = Inches(0.2)
        step = Inches(0.17)
        base = Inches(0.27)
        right = Inches(inner_w - 0.12 - 0.02)
        level, n = 0, 0
        first = True
        KW = {"For": ("for ", " do"), "If": ("if ", " then"), "ElsIf": ("else if ", " then"),
              "While": ("while ", " do")}
        for raw in alg.strip().splitlines():
            line = raw.strip()
            if not line:
                continue
            m = re.match(r"\\([A-Za-z]+)", line)
            cmd = m.group(1)
            rest = line[m.end():]
            comment = None
            ci = rest.find("\\Comment")
            if ci >= 0:
                comment, _ = read_group(rest, skip_ws(rest, ci + len("\\Comment")))
                rest = rest[:ci]
            numbered = cmd != "Require" and cmd != "Ensure"
            lvl = level
            if cmd in ("ElsIf", "Else", "EndIf", "EndFor", "EndWhile"):
                lvl = level - 1
            runs = []
            if cmd in ("Require", "Ensure"):
                runs = [(cmd + ": ", {"b": True})] + R(rest)
            elif cmd == "State":
                runs = R(rest)
            elif cmd in KW:
                cond, _ = read_group(rest, skip_ws(rest, 0))
                runs = [(KW[cmd][0], {"b": True})] + R(cond) + [(KW[cmd][1], {"b": True})]
            elif cmd == "Else":
                tail = re.sub(r"^\\\s", "", rest).strip()
                runs = [("else", {"b": True})] + ([(" ", {})] + R(tail) if tail else [])
            elif cmd in ("EndIf", "EndFor", "EndWhile"):
                runs = [({"EndIf": "end if", "EndFor": "end for", "EndWhile": "end while"}[cmd], {"b": True})]
            elif cmd == "Return":
                runs = [("return ", {"b": True})] + R(rest)
            else:
                raise ValueError("unsupported algorithmic command " + cmd)
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            first = False
            left = base + step * lvl if numbered else Inches(0)
            pfmt(p, align=WD_ALIGN_PARAGRAPH.LEFT, before=0, after=0)
            p.paragraph_format.line_spacing = 1.0
            ts = p.paragraph_format.tab_stops
            if numbered:
                n += 1
                p.paragraph_format.left_indent = left
                p.paragraph_format.first_line_indent = -left
                ts.add_tab_stop(num_tab, WD_TAB_ALIGNMENT.RIGHT)
                ts.add_tab_stop(left, WD_TAB_ALIGNMENT.LEFT)
                fmt_run(p.add_run("\t%d:\t" % n), 8)
            else:
                p.paragraph_format.left_indent = Inches(0.27)
                p.paragraph_format.first_line_indent = -Inches(0.27)
            add_runs(p, runs, size)
            if comment is not None:
                ts.add_tab_stop(right, WD_TAB_ALIGNMENT.RIGHT)
                add_runs(p, [("\t\u25b7 ", {})] + R(comment), size)
            if cmd in KW and cmd != "ElsIf":
                level += 1
            elif cmd in ("EndIf", "EndFor", "EndWhile"):
                level -= 1
        for prow in table.rows:
            for c in prow.cells:
                for pp in c.paragraphs:
                    pp.paragraph_format.keep_with_next = True
        B.spacer(8)
        # last paragraph of the box must not be glued to the following text
        cell.paragraphs[-1].paragraph_format.keep_with_next = False

    def emit_equation(body):
        lab = re.search(r"\\label\{([^}]*)\}", body)
        num = LABELS[lab.group(1)]
        body = re.sub(r"\\label\{[^}]*\}", "", body).strip()
        p = doc.add_paragraph()
        pfmt(p, align=WD_ALIGN_PARAGRAPH.LEFT, indent=Pt(0), before=4, after=4)
        ts = p.paragraph_format.tab_stops
        ts.add_tab_stop(Inches((COL_W - 0.25) / 2), WD_TAB_ALIGNMENT.CENTER)
        ts.add_tab_stop(Inches(COL_W), WD_TAB_ALIGNMENT.RIGHT)
        fmt_run(p.add_run("\t"), 10)
        cb = body.find("\\begin{cases}")
        if cb >= 0:
            lhs = body[:cb]
            ce = body.index("\\end{cases}")
            rows = [r for r in split_top(body[cb + len("\\begin{cases}"):ce], "\\\\") if r.strip()]
            cells = [[clean_runs(inline(c.strip(), {"_m": True}, None, True)) for c in split_top(r, "&")] for r in rows]
            om = omml_cases(clean_runs(inline(lhs, {"_m": True}, None, True)), cells)
        else:
            om = m_el("oMath")
            m_runs(om, clean_runs(inline(body, {"_m": True}, None, True)))
        p._p.append(om)
        fmt_run(p.add_run("\t(%s)" % num), 10)

    def emit_list(body):
        items = [it.strip() for it in re.split(r"\\item\b", body)[1:]]
        for n, it in enumerate(items, 1):
            p = B.par([("%d)\t" % n, {})] + R(it), indent=None, left=Inches(0.17), hanging=Inches(0.17))
            p.paragraph_format.tab_stops.add_tab_stop(Inches(0.17))

    # ---- body ---------------------------------------------------------------
    order = ["00_abstract", "01_intro", "02_related", "03_method", "04_impl", "05_results", "06_discussion",
             "07_conclusion"]
    for name in order:
        for blk in blocks(load_tex(name)):
            kind = blk[0]
            if kind == "section":
                counters["section"] += 1
                counters["subsection"] = 0
                B.heading(1, [(ROMAN[counters["section"]] + ".\u2002", {})] + R(blk[1]))
            elif kind == "subsection":
                counters["subsection"] += 1
                B.heading(2, [(chr(64 + counters["subsection"]) + ".\u2002", {})] + R(blk[1]))
            elif kind == "para":
                B.par(R(blk[1]), indent=(Pt(0) if blk[2] else PARINDENT))
            else:
                env, body = blk[1], blk[2]
                if env == "abstract":
                    B.par([("Abstract", {"b": True, "i": True}), ("\u2014", {"b": True})] + R(body.strip(), {"b": True}),
                          size=9, indent=PARINDENT, after=2)
                elif env == "IEEEkeywords":
                    B.par([("Index Terms", {"b": True, "i": True}), ("\u2014", {"b": True})] + R(body.strip(), {"b": True}),
                          size=9, indent=PARINDENT, after=4)
                elif env == "enumerate":
                    emit_list(body)
                elif env == "equation":
                    emit_equation(body)
                elif env in ("table", "table*"):
                    tb = parse_table(body)
                    if env == "table*":
                        B.set_cols(1)
                    emit_table(tb, env == "table*")
                    if env == "table*":
                        B.set_cols(2)
                elif env in ("figure", "figure*"):
                    if env == "figure*":
                        B.set_cols(1)
                    emit_figure(body, env == "figure*")
                    if env == "figure*":
                        B.set_cols(2)
                elif env == "algorithm":
                    emit_algorithm(body)
                else:
                    raise ValueError("unsupported environment " + env)

    # ---- references ------------------------------------------------------------
    B.heading(1, [("References", {})])
    bbl = strip_comments((PAPER / "main.bbl").read_text(encoding="utf-8"))
    entries = re.split(r"\\bibitem\{([^}]*)\}", bbl)
    keys = entries[1::2]
    texts = entries[2::2]
    for k, (key, txt) in enumerate(zip(keys, texts), 1):
        txt = txt.split("\\end{thebibliography}")[0]
        txt = re.sub(r"\\hskip[^\\]*\\relax", " ", txt)
        if CITES.get(key) != k:
            raise RuntimeError("bbl/aux numbering mismatch for %s" % key)
        p = B.par([("[%d]\t" % k, {})] + R(txt.strip()), size=8, indent=None, left=Inches(0.3),
                  hanging=Inches(0.3), after=1.5)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))
    B.finish()
    unused = set(keys) - USED_CITES
    if unused:
        print("warning: bibliography entries never cited in text:", sorted(unused))
    doc.save(str(OUT_DOCX))
    print("wrote", OUT_DOCX)


# --------------------------------------------------------------------------
# Word rendering
# --------------------------------------------------------------------------
def render_pdf():
    ps = r"""
$ErrorActionPreference = 'Stop'
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
try {
  $d = $w.Documents.Open('%s', $false, $true)
  $d.Repaginate()
  $d.SaveAs2('%s', 17)
  $d.Close(0)
} finally { $w.Quit() }
""" % (str(OUT_DOCX), str(OUT_PDF))
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout.strip(), r.stderr.strip())
        return False
    print("wrote", OUT_PDF, "(%d pages)" % len(fitz.open(str(OUT_PDF))))
    return True


def rasterize_pages(outdir, dpi=70):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    d = fitz.open(str(OUT_PDF))
    for i, pg in enumerate(d, 1):
        pg.get_pixmap(dpi=dpi).save(str(out / ("page-%02d.png" % i)))
    print("rasterized", len(d), "pages to", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true", help="render the .docx to PDF through Microsoft Word")
    ap.add_argument("--png", metavar="DIR", help="rasterize the Word PDF pages into DIR")
    ap.add_argument("--dpi", type=int, default=70)
    a = ap.parse_args()
    build()
    if a.pdf or a.png:
        if not render_pdf():
            sys.exit(1)
    if a.png:
        rasterize_pages(a.png, a.dpi)
