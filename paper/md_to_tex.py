#!/usr/bin/env python3
"""Generate paper5.tex as a complete, unabridged LaTeX counterpart of paper5.md."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, "paper5.md")).read()
lines = md.split("\n")
BT = chr(96)

def esc(t):
    out = []
    for ch in t:
        if ch in "&%#_":
            out.append("\\" + ch)
        elif ch == "$":
            out.append("\\$")
        elif ch == "{":
            out.append("\\{")
        elif ch == "}":
            out.append("\\}")
        elif ch == "~":
            out.append("\\textasciitilde{}")
        elif ch == "^":
            out.append("\\textasciicircum{}")
        elif ch == "\\":
            out.append("\\textbackslash{}")
        else:
            out.append(ch)
    return "".join(out)


BS = chr(92)

def brk(t):
    # allow line breaks after ':', '-', '/' inside texttt and long tokens in table cells
    def fix(m):
        inner = m.group(1)
        inner = re.sub(r"([:\-/])", lambda q: q.group(1) + BS + "allowbreak{}", inner)
        return BS + "texttt{" + inner + "}"
    t = re.sub(r"\\texttt\{([^{}]*)\}", fix, t)
    t = re.sub(r"(?<=[0-9A-Za-z])/(?=[0-9A-Za-z])", lambda q: "/" + BS + "allowbreak{}", t)
    return t

footnote_ctx = [False]

def inline(t):
    holds = []
    def hold(s):
        holds.append(s)
        return "\x00%d\x00" % (len(holds) - 1)
    t = re.sub(r"<sub>(.*?)</sub>", lambda m: hold("$_{" + inline(m.group(1)) + "}$"), t)
    t = re.sub(r"<sup>(.*?)</sup>", lambda m: hold("$^{" + inline(m.group(1)) + "}$"), t)
    t = re.sub(BT + "([^" + BT + "]*)" + BT, lambda m: hold("\\texttt{" + esc(m.group(1)) + "}"), t)
    def link(m):
        txt, url = m.group(1), m.group(2)
        return hold("\\href{" + url.replace("#", "\\#").replace("%", "\\%") + "}{" + inline(txt) + "}")
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
    t = esc(t)
    # footnote markers: asterisk after a non-space char, followed by space, '|', or end
    if footnote_ctx[0]:
        t = re.sub(r"(?<=[\d)`])\*(?=\s|/|\t|$)", "\x01", t)
    def _emph(seg):
        return re.sub(r"(?<!\*)\*(?!\*)([^*]+?)(?<!\*)\*(?!\*)", lambda m: chr(92) + "emph{" + m.group(1) + "}", seg)
    t = re.sub(r"\*\*(.+?)\*\*", lambda m: chr(92) + "textbf{" + _emph(m.group(1)) + "}", t)
    t = _emph(t)
    t = t.replace("\x01", "*")
    t = t.replace("*", chr(92) + "textasteriskcentered{}")
    prev = None
    while prev != t:
        prev = t
        t = re.sub("\x00(\\d+)\x00", lambda m: holds[int(m.group(1))], t)
    return t

title = lines[0][2:].strip()
meta = {}
body_start = 0
for i, l in enumerate(lines[1:], 1):
    m = re.match(r"\*\*(Author|Date|Version|Related Work):\*\*\s*(.*)", l)
    if m:
        meta[m.group(1)] = m.group(2).strip()
    if l.strip() == "---" and i > 3:
        body_start = i + 1
        break

out = []
i = body_start
in_refs = False
while i < len(lines):
    l = lines[i]
    s = l.strip()
    if not s or s == "---":
        i += 1
        continue
    if s.startswith("## "):
        h = s[3:]
        if h == "Abstract":
            out.append("\\begin{abstract}")
            i += 1
            while i < len(lines) and not lines[i].strip():
                i += 1
            out.append(inline(lines[i].strip()))
            out.append("\\end{abstract}")
            i += 1
            continue
        if h.endswith("References"):
            in_refs = True
            out.append("\\section*{References}")
            out.append("\\begin{enumerate}\\small")
            i += 1
            continue
        out.append("\\section{" + inline(re.sub(r"^\d+\.\s*", "", h)) + "}")
        i += 1
        continue
    if s.startswith("### "):
        out.append("\\subsection{" + inline(re.sub(r"^\d+\.\d+\s*", "", s[4:])) + "}")
        i += 1
        continue
    if in_refs and re.match(r"^\d+\. ", s):
        out.append("\\item " + inline(re.sub(r"^\d+\. ", "", s)))
        i += 1
        continue
    m = re.match(r"^!\[(.*?)\]\((.*?)\)$", s)
    if m:
        pdf = os.path.splitext(m.group(2))[0] + ".pdf"
        out.append("\\begin{figure}[htbp]\n\\centering\n\\includegraphics[width=\\textwidth]{" + pdf + "}\n\\end{figure}")
        i += 1
        continue
    if s.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            rows.append(lines[i].strip())
            i += 1
        parsed = []
        for r in rows:
            cells = [c.strip() for c in r.strip("|").split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                continue
            parsed.append(cells)
        ncol = len(parsed[0])
        size = BS + ("tiny" if ncol >= 10 else "scriptsize")
        weights = []
        for j in range(ncol):
            lens = [len(re.sub(r"[*]", "", r[j]).replace(BT, "")) if j < len(r) else 0 for r in parsed]
            body = sorted(lens[1:]) or [1]
            med = float(sorted(lens)[len(lens)//2] or 1)
            w = max(6.0, min(float(max(body)), 3.0 * med + 4.0))
            weights.append(w)
        tot = sum(weights)
        cols = []
        for w in weights:
            cols.append(">{" + BS + "raggedright" + BS + "arraybackslash" + BS + "hsize=%.3f" % (ncol * w / tot) + BS + "hsize}X")
        colspec = "".join(cols)
        env = "sidewaystable" if ncol >= 10 else "table"
        out.append(BS + "begin{" + env + "}")
        out.append(BS + "centering" + chr(10) + size + chr(10) + BS + "setlength{" + BS + "tabcolsep}{2pt}" + chr(10) + BS + "begin{tabularx}{" + (BS + "textheight" if env == "sidewaystable" else BS + "textwidth") + "}{" + colspec + "}" + chr(10) + BS + "toprule")
        footnote_ctx[0] = True
        out.append(" & ".join(brk("\\textbf{" + inline(c) + "}") for c in parsed[0]) + " \\\\")
        out.append("\\midrule")
        for r in parsed[1:]:
            out.append(" & ".join(brk(inline(c)) for c in r) + " \\\\")
        out.append(BS + "bottomrule" + chr(10) + BS + "end{tabularx}" + chr(10) + BS + "end{" + env + "}")
        footnote_ctx[0] = False
        continue
    if re.match(r"^\d+\.\s+", s) and not in_refs:
        items = []
        while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
            items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
            i += 1
        out.append("\\begin{enumerate}")
        for it in items:
            out.append("\\item " + inline(it))
        out.append("\\end{enumerate}")
        continue
    if s.startswith("**Table "):
        out.append("\\noindent " + inline(s) + "\n")
    elif s.startswith("**Figure "):
        if out and out[-1].endswith("\\end{figure}"):
            out[-1] = out[-1].replace("\n\\end{figure}", "\n\\caption*{" + inline(s) + "}\n\\end{figure}")
        else:
            out.append(inline(s) + "\n")
    else:
        out.append(inline(s) + "\n")
    i += 1
if in_refs:
    out.append("\\end{enumerate}")

preamble = r"""\documentclass[11pt,letterpaper]{article}
\usepackage[margin=0.8in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{rotating}
\usepackage{array}
\usepackage{caption}
\usepackage{xcolor}
\usepackage[hyphens]{url}
\usepackage[colorlinks=true,linkcolor=blue!50!black,urlcolor=blue!50!black,citecolor=blue!50!black]{hyperref}
\usepackage{enumitem}
\setlist{nosep}
\setlength{\parskip}{4pt}
\setlength{\parindent}{0pt}
"""
UNI = {
    '–': '\\textendash{}',
    '—': '\\textemdash{}',
    '×': '$\\times$',
    '−': '-',
    '≥': '$\\geq$',
    '≤': '$\\leq$',
    'π': '$\\pi$',
    'β': '$\\beta$',
    'Δ': '$\\Delta$',
    '→': '$\\rightarrow$',
    '†': '$\\dagger$',
    '‡': '$\\ddagger$',
    '±': '$\\pm$',
}
doc = preamble + "\n\\title{\\textbf{" + inline(title) + "}}\n\\author{" + inline(meta.get("Author", "")) + "}\n\\date{" + inline(meta.get("Date", "")) + " \\\\ \\small Version: " + inline(meta.get("Version", "")) + "}\n\n\\begin{document}\n\\maketitle\n\n\\noindent\\textbf{Related Work:} " + inline(meta.get("Related Work", "")) + "\n\n" + "\n".join(out) + "\n\n\\end{document}\n"
for _k, _v in UNI.items():
    doc = doc.replace(_k, _v)
open(os.path.join(HERE, "paper5.tex"), "w").write(doc)
print("wrote paper5.tex")
