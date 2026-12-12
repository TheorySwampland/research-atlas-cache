# /// script
# requires-python = ">=3.12"
# dependencies = ["reportlab>=4,<6"]
# ///
"""Build the review copy from the Markdown sections with uv run manuscript.py."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import shutil
import subprocess

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
TEXT = [
    "proof", "regulator", "stress", "arc", "response", "comparison", "mixing",
    "support", "local-operation", "localization", "charged-bound", "vacuum",
    "null-current", "gauge", "mass-packet", "angular", "reference",
]
RUNNING = [
    "Statement and proof", "Spatial continuum limit", "Energy and propagation",
    "Interval closure", "Mass comparison", "Chiral variational principle",
    "Current mixture", "Bounded current algebra", "Local multiplier",
    "Localization", "Charged response", "Cone and stress spectrum",
    "Null current comparison", "Thermal gauge history", "Bounded mass packet",
    "Optional angular estimate", "Source and mathematical input",
]
TEMP = ROOT / "tmp" / "pdfs"
OUTPUT = ROOT / "output" / "pdf" / "atlas-66.pdf"


def cover() -> None:
    """Make the front page and dependency diagram as vector artwork."""
    width, height = A4
    page = canvas.Canvas(str(TEMP / "cover.pdf"), pagesize=A4, invariant=True)
    ink, aqua, pale = "#172D3D", "#00685F", "#B3C8C8"
    muted, paper = "#425762", "#F8FAF8"
    page.setFillColor(HexColor(paper))
    page.rect(0, 0, width, height, fill=1, stroke=0)

    def put(x, top, s, size=11, face="Helvetica", color=ink, right=False):
        page.setFillColor(HexColor(color))
        page.setFont(face, size)
        draw = page.drawRightString if right else page.drawString
        draw(x, height - top, s)

    def line(x0, y0, x1, y1, color=pale, weight=0.7):
        page.setLineWidth(weight)
        page.setStrokeColor(HexColor(color))
        page.line(x0, height - y0, x1, height - y1)

    def marker(x, y):
        page.setFillColor(HexColor(aqua))
        page.circle(x, height - y, 2.8, fill=1, stroke=0)

    x, end, mid = 55, width - 55, width / 2
    put(x, 58, "THEORETICAL PHYSICS RESEARCH ATLAS", 9, "Helvetica-Bold", aqua)
    put(end, 58, "PROBLEM  066", 9, "Helvetica-Bold", aqua, True)
    line(x, 73, end, 73, aqua, 1.1)
    put(x, 145, "Small-mass k-string sine law", 35, "Times-Bold")
    put(x, 189, "in SU(N) adjoint QCD", 35, "Times-Bold")
    offset = page.stringWidth("in SU(N) adjoint QCD", "Times-Bold", 35)
    put(x + offset + 1.5, 197, "2", 22, "Times-Bold")
    put(x, 237, "A proposed proof for the revised spectral problem of 29 October 2026", 12,
        "Times-Italic", muted)
    put(x, 272, "Lacia    /    atlas-66", 11, "Helvetica-Bold")
    put(end, 272, "12 December 2026   UTC", 10, "Helvetica", muted, True)
    line(x, 299, end, 299)
    put(x, 333, "PROOF STRUCTURE", 9, "Helvetica-Bold", aqua)
    put(x, 364, "02 - 05", 10, "Helvetica-Bold", aqua)
    put(x+59, 365, "Regulator, propagation and the ordered limits", 16, "Times-Bold")
    put(x+59, 386, "The mass derivative becomes a variational problem on long circles.",
        10.5, "Times-Roman", muted)
    left, right = x+9, mid+22
    line(mid, 403, mid, 424)
    line(left, 424, right, 424)
    for xx in (left, right):
        line(xx, 424, xx, 444)
        marker(xx, 444)
    for xx, a, b, c, d, e in [
        (left, "06 - 11", "Flux dependence", "The chiral energy comparison and",
         "the sharp local multiplier bound", "fix the relative mass slopes."),
        (right, "12 - 15", "Strict sign", "The stress gap and a lower bound",
         "for the same thermal packet exclude", "a zero neutral response."),
    ]:
        put(xx+13, 447, a, 10, "Helvetica-Bold", aqua)
        put(xx, 479, b, 18, "Times-Bold")
        for k, phrase in enumerate((c, d, e)):
            put(xx, 501+15*k, phrase, 11, "Times-Roman", muted)
        line(xx, 548, xx, 570)
    line(left, 570, right, 570)
    line(mid, 570, mid, 590)
    marker(mid, 590)
    put(x, 625, "01", 10, "Helvetica-Bold", aqua)
    put(x+59, 626, "Theorem and combination of the two arguments", 16, "Times-Bold")
    put(x+59, 648, "One positive coefficient and one small-mass interval at every fixed rank.",
        10.5, "Times-Roman", muted)
    line(x, 706, end, 706)
    put(x, 735, "REVIEW COPY", 9, "Helvetica-Bold", aqua)
    put(x, 756, "The complete argument awaits independent review. Section 16 is an optional alternative.",
        10.3, "Times-Roman", muted)
    put(x, 774, "Internal links lead to the proof sections. External links identify the source material.",
        10.3, "Times-Roman", muted)
    page.showPage()
    page.save()


PREAMBLE = r"""
\documentclass[a4paper,11pt]{article}
\usepackage[margin=26mm,top=25mm,bottom=26mm,headheight=22pt,headsep=7mm,footskip=13mm]{geometry}
\usepackage{amsmath,amsthm}
\usepackage[no-math]{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont[Scale=MatchLowercase]{TeX Gyre Heros}
\usepackage[noOT1]{newpxmath}
\IfFileExists{yurie-thm.sty}{\usepackage{yurie-thm}}{\newtheorem{theorem}{Theorem}[section]}
\usepackage[expansion=false]{microtype}
\usepackage{xcolor,graphicx,pdfpages,enumitem,fancyhdr,titlesec,needspace}
\definecolor{ink}{HTML}{172D3D}
\definecolor{teal}{HTML}{00685F}
\definecolor{slate}{HTML}{425762}
\definecolor{rulegray}{HTML}{B3C8C8}
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=teal,urlcolor=teal,citecolor=teal,bookmarksdepth=2,
  pdfauthor={Lacia (atlas-66)},pdftitle={Small-mass k-string sine law in SU(N) adjoint QCD2},
  pdfsubject={Proposed proof for revised Atlas problem 66}}
\usepackage{bookmark}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4.2pt plus 1pt minus 1pt}
\setlength{\emergencystretch}{2em}
\setcounter{tocdepth}{1}
\setlist{leftmargin=1.55em,itemsep=3pt,parsep=2pt,topsep=3pt}
\setlist[itemize]{label={\color{teal}\textbullet}}
\titleformat{\section}[display]{\color{ink}\bfseries\LARGE\raggedright}
  {\sffamily\bfseries\small\color{teal}SECTION\enspace\thesection}{4pt}{}
\titleformat{\subsection}{\color{ink}\bfseries\large\raggedright}
  {\color{teal}\thesubsection}{0.65em}{}
\titleformat{\subsubsection}{\sffamily\bfseries\normalsize\color{teal}\raggedright}
  {\thesubsubsection}{0.65em}{}
\titlespacing*{\section}{0pt}{0pt}{9pt}
\titlespacing*{\subsection}{0pt}{13pt}{4pt}
\titlespacing*{\subsubsection}{0pt}{10pt}{3pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\sffamily\footnotesize\bfseries\color{teal}ATLAS\enspace 066}
\fancyhead[R]{\sffamily\footnotesize\color{slate}\nouppercase{\rightmark}}
\fancyfoot[L]{\sffamily\footnotesize\color{slate}Lacia\enspace /\enspace Proposed proof\enspace /\enspace 12 December 2026}
\fancyfoot[R]{\sffamily\bfseries\color{ink}\thepage}
\renewcommand{\headrule}{\hbox to\headwidth{\color{rulegray}\leaders\hrule height 0.5pt\hfill}}
\renewcommand{\subsectionmark}[1]{}
\raggedbottom
\widowpenalty=10000
\clubpenalty=10000
\displaywidowpenalty=10000
\newsavebox{\formulabox}
\newcommand{\fitformula}[1]{%
  \sbox{\formulabox}{$\displaystyle #1$}%
  \ifdim\wd\formulabox>0.995\linewidth
    \typeout{FORMULA-SIZE \the\wd\formulabox\space LINE \the\inputlineno}%
    \resizebox{0.995\linewidth}{!}{\usebox{\formulabox}}%
  \else\usebox{\formulabox}\fi}
\begin{document}
\includepdf[pages=1,pagecommand={\thispagestyle{empty}}]{cover.pdf}
\markright{Reading order}
\renewcommand{\contentsname}{Reading order}
\tableofcontents
\par\bigskip
{\small\color{slate}
Equation labels are local to each section. Section 1 gives
the full chain of implications. Sections 2 to 5 construct the shared analytic
input. The two subsequent arguments may be checked separately. Section 16
contains an unused angular comparison and a conditional point-field alternative.
Section 17 records the source versions and the mathematical input.
\par}
"""



def escape(s: str) -> str:
    special = {"#": r"\#", "%": r"\%", "&": r"\&", "_": r"\_", "~": r"\textasciitilde{}",
               "{": r"\{", "}": r"\}", "–": "-", "—": "-"}
    return "".join(special.get(c, c) for c in s)


INLINE = re.compile(
    r"\$([^$\n]+)\$|\[([^\]\n]+)\](?:\(([\w-]+\.md)\)|\[([\w-]+)\])"
    r"|\*\*([^*]+)\*\*|`([^`]+)`|(?<!\*)\*([^*\n]+)\*(?!\*)"
)


def inline(s: str, refs: dict[str, str]) -> str:
    parts, start = [], 0
    for m in INLINE.finditer(s):
        parts.append(escape(s[start:m.start()]))
        math, label, link, key, bold, code, emphasis = m.groups()
        if math:
            parts.append("$" + math + "$")
        elif link:
            stem = Path(link).stem
            if stem not in TEXT:
                raise ValueError(f"Unknown section {link}")
            parts.append(r"\hyperref[sec:" + stem + "]{" + escape(label)
                         + r"~(\S\ref*{sec:" + stem + "})}")
        elif key:
            parts.append(r"\href{" + refs[key].replace("#", r"\#") + "}{" + inline(label, refs) + "}")
        elif bold:
            parts.append(r"\textbf{" + inline(bold, refs) + "}")
        elif code:
            parts.append(r"\texttt{" + escape(code) + "}")
        else:
            parts.append(r"\emph{" + inline(emphasis, refs) + "}")
        start = m.end()
    parts.append(escape(s[start:]))
    return "".join(parts)


def display(lines: list[str]) -> str:
    body = "\n".join(lines).strip()
    tag = re.search(r"\\tag\{([^}]+)\}", body)
    if tag:
        body = body[:tag.start()] + body[tag.end():]
    body = body.replace(r"\begin{split}", r"\begin{aligned}").replace(r"\end{split}", r"\end{aligned}")
    return (r"\begin{equation*}\fitformula{" + "\n" + body.strip() + "\n}"
            + (tag.group() if tag else "") + r"\end{equation*}")


def section(stem: str, running: str) -> str:
    source = (ROOT / (stem + ".md")).read_text(encoding="utf-8")
    refs = dict(re.findall(r"^\[([\w-]+)\]: +(\S+)", source, re.MULTILINE))
    lines = source.splitlines()
    title = inline(lines[0].removeprefix("# "), refs)
    if stem == "proof":
        title = "Statement and proof of the sine law"
    out = [r"\clearpage", r"\section{" + title + r"}\label{sec:" + stem + "}",
           r"\markright{\thesection\enspace " + escape(running) + "}"]
    if stem == "reference":
        out.append(r"\raggedright")
    index, listing, theorem, proof = 1, None, False, False
    while index < len(lines):
        raw = lines[index]
        line = raw.strip()
        index += 1
        if not line or re.match(r"^\[[\w-]+\]:\s", line):
            continue
        if line == "$$":
            math = []
            while lines[index].strip() != "$$":
                math.append(lines[index])
                index += 1
            index += 1
            out.append(display(math))
            continue
        item = re.match(r"^(\*|\d+\.) (.+)", line)
        if listing and not item and not raw.startswith("    "):
            out.append(r"\end{" + listing + "}")
            listing = None
        if item:
            kind = "itemize" if item[1] == "*" else "enumerate"
            if not listing:
                listing = kind
                out.append(r"\begin{" + listing + "}")
            if kind != listing:
                raise ValueError("Unexpected adjacent list")
            out.append(r"\item " + inline(item[2], refs))
            continue
        if line.startswith("#"):
            if proof:
                out.append(r"\end{proof}")
                proof = False
            if line in {"## Equality at zero mass", "## Application of the stress gap"}:
                out.append(r"\Needspace{.60\textheight}")
            else:
                out.append(r"\Needspace{7\baselineskip}")
            cmd = "subsubsection" if line.startswith("###") else "subsection"
            out.append("\\" + cmd + "{" + inline(line.lstrip("# "), refs) + "}")
            if stem == "proof" and line == "## Proof of the theorem":
                out.append(r"\begin{proof}")
                proof = True
            continue
        if line.startswith("**Theorem.** "):
            out.append(r"\medskip\begin{theorem}\enspace")
            theorem = True
            line = line.removeprefix("**Theorem.** ")
        elif theorem and line.startswith("The proof gives"):
            out.append(r"\end{theorem}\smallskip")
            theorem = False
        if stem == "angular" and line.startswith("Under the stress gap, apply"):
            out.append(r"\Needspace{16\baselineskip}")
        if line.startswith("**Step "):
            out.append(r"\Needspace{5\baselineskip}")
        out.append(inline(line, refs))
        if index == len(lines) or not lines[index].strip():
            out.append("")
    if listing:
        out.append(r"\end{" + listing + "}")
    if theorem or proof:
        raise ValueError(f"Unclosed environment in {stem}")
    return "\n".join(out)


def build(preview: bool) -> None:
    TEMP.mkdir(parents=True, exist_ok=True)
    cover()
    article = [PREAMBLE]
    article.extend(section(s, r) for s, r in zip(TEXT, RUNNING, strict=True))
    article.append(r"\end{document}")
    (TEMP / "atlas-66.tex").write_text("\n\n".join(article) + "\n", encoding="utf-8")
    command = ["latexmk", "-lualatex", "-outdir=.aux", "-auxdir=.aux", "-synctex=0",
               "-interaction=nonstopmode", "-file-line-error", "-halt-on-error", "atlas-66.tex"]
    with (TEMP / "build.log").open("w") as log:
        subprocess.run(command, cwd=TEMP, stdout=log, stderr=subprocess.STDOUT, check=True)
    result = TEMP / ".aux" / "atlas-66.pdf"
    if preview:
        print(result)
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(result, OUTPUT)
        print(OUTPUT)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Keep the PDF in the build directory.")
    build(parser.parse_args().preview)
