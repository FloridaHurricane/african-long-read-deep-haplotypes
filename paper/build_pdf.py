#!/usr/bin/env python3
"""Build paper5.pdf from paper5.md (Markdown -> HTML -> headless Chrome), matching Paper 4 layout."""
import os, re, subprocess
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "paper5.md")).read()
body = markdown.markdown(src, extensions=["tables", "sane_lists"])
body = re.sub(r"(</p>\s*)<p><strong>(Figure \d\.)</strong>", r"\1<p class=\"caption\"><strong>\2</strong>", body)
body = re.sub(r"(<p><strong>Table \d+\.</strong>.*?</p>\s*<table>.*?</table>)", r"<div class=\"table-block\">\1</div>", body, flags=re.S)

css = """
@page { size: Letter; margin: 0.78in 0.78in 0.82in 0.78in; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Tinos', 'Times New Roman', serif; font-size: 10.2pt; line-height: 1.38; color: #1b1b1b; }
h1 { font-size: 17pt; line-height: 1.22; margin: 0 0 10px 0; color: #111; }
h2 { font-size: 14pt; color: #1f4e79; margin: 16px 0 7px 0; page-break-after: avoid; }
h3 { font-size: 11.2pt; color: #1f4e79; margin: 12px 0 5px 0; page-break-after: avoid; }
p { margin: 0 0 7.5px 0; text-align: justify; hyphens: auto; }
ul, ol { margin: 0 0 8px 0; padding-left: 20px; }
li { margin-bottom: 3.5px; text-align: justify; }
hr { border: 0; border-top: 1.2px solid #1f4e79; margin: 10px 0; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.2pt; background: #f1f3f5; padding: 0 2px; border-radius: 2px; }
a { color: #1f4e79; text-decoration: none; }
img { display: block; max-width: 100%; margin: 9px auto 4px auto; page-break-inside: avoid; }
p.caption { font-size: 8.9pt; line-height: 1.32; margin-bottom: 11px; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 5px 0 10px 0; font-size: 7.2pt; page-break-inside: avoid; }
th { background: #e8eef4; border-bottom: 1.2px solid #1f4e79; border-top: 1.2px solid #1f4e79; padding: 2.8px 3px; text-align: center; }
td { border-bottom: 0.6px solid #c9d3dc; padding: 2.5px 3px; text-align: center; vertical-align: top; }
td:first-child, th:first-child { text-align: left; }
sub, sup { font-size: 74%; }
.table-block { page-break-inside: avoid; break-inside: avoid; margin: 6px 0 10px 0; }
.table-block p { margin-bottom: 4px; font-size: 9.1pt; }
.abstract { background: #f3f6f9; border-left: 3px solid #9db8d2; padding: 8px 12px; margin-bottom: 8px; }
.abstract p { margin: 0; font-size: 9.6pt; }
.refs ol { padding-left: 22px; }
.refs li { font-size: 8.9pt; margin-bottom: 2.5px; text-align: left; }
"""

m = re.search(r'(<h2>Abstract</h2>\s*)(.*?)(\s*<hr />)', body, flags=re.S)
if m:
    body = body[:m.start()] + m.group(1) + '<div class="abstract">' + m.group(2) + '</div>' + m.group(3) + body[m.end():]
m = re.search(r'<h2>6\. References</h2>', body)
if m:
    body = body[:m.end()] + '<div class="refs">' + body[m.end():] + '</div>'

html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Paper 5</title><style>{css}</style></head><body>{body}</body></html>"
open(os.path.join(HERE, "paper5.html"), "w").write(html)
out = os.path.join(HERE, "paper5.pdf")
subprocess.run([
    "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={out}",
    "file://" + os.path.join(HERE, "paper5.html")
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("built", out)
