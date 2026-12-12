# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab>=4.2,<6", "pypdf>=5,<8"]
# ///
"""Compose the reading edition from the proof modules. Run with uv run render.py."""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
TMP = ROOT / "tmp" / "pdfs"
OUT = ROOT / "output" / "pdf" / "proof.pdf"
ATLAS = "https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md"
SECTIONS = {
    "proof": "Statement and structure",
    "domain": "Uniform domain",
    "neutral": "Neutral scaling",
    "line": "One charged line",
    "scheme": "Simultaneous normalization",
    "photon-norm": "Photon cuts at fixed total momentum",
    "photon": "Neutral decomposition",
    "position": "Large spacetime regions",
    "timelike": "Timelike comparison",
    "limit": "Adiabatic limit and identities",
    "reference": "Source and scope",
}


def cover(output: Path, edition: str) -> None:
    c = canvas.Canvas(str(output), pagesize=A4, invariant=1)
    width, height = A4
    left = 65
    ink, teal, quiet = map(HexColor, ("#162E3E", "#08645F", "#47606B"))

    def line(y, msg, font="Helvetica", size=11.0, color=ink):
        assert c.stringWidth(msg, font, size) < width - 2 * left, msg
        c.setFont(font, size)
        c.setFillColor(color)
        c.drawString(left, height - y, msg)

    c.setStrokeColor(teal)
    c.setLineWidth(1.1)
    c.line(left, height - 71, width - left, height - 71)
    line(58, "THEORETICAL PHYSICS RESEARCH ATLAS     /     109", "Helvetica-Bold", 10, teal)
    line(160, "Modified scattering", "Times-Bold", 45)
    line(211, "with a uniform test domain", "Times-Bold", 39)
    line(252, "The adiabatic limit in massive-electron QED", "Times-Italic", 21, teal)
    line(316, "Mathematical research draft for review", "Helvetica-Bold", 12, quiet)
    line(339, "Lacia     /     atlas-109     /     12 December 2026", "Helvetica", 11, quiet)
    c.setLineWidth(0.55)
    c.setStrokeColor(HexColor("#A9BDBE"))
    c.line(left, height - 386, width - left, height - 386)
    line(425, "PROPOSED RESULT", "Helvetica-Bold", 10, teal)
    for i, part in enumerate((
        "For a single choice of time-ordered products, we give an argument for",
        "switching-independent scattering forms at every fixed order. The proof",
        "also treats the uniform domain of the profile intertwiners, covariance",
        "under a change of profile, and compatibility with the free BRST charge.",
    )):
        line(459 + 21 * i, part, "Times-Roman", 14)
    line(610, "DECISIVE ESTIMATE", "Helvetica-Bold", 10, teal)
    for i, part in enumerate((
        "A variation of the entire dressed series by a switch vanishing at the",
        "origin decays by a positive power of the switching radius. This controls",
        "both the logarithmic radius derivative and interpolation between switches.",
    )):
        line(642 + 20 * i, part, "Times-Roman", 13.5)
    c.line(left, height - 744, width - left, height - 744)
    line(769, "Statement a722fedb   /   16 November 2026", "Helvetica", 10, quiet)
    c.setFillColor(quiet)
    c.setFont("Helvetica", 10)
    c.drawRightString(width - left, height - 769, "Reading edition   " + edition)
    c.showPage()
    c.save()


def clean(s: str) -> str:
    s = s.replace("–", "--").replace("—", "---").replace("“", "``").replace("”", "''")
    return re.sub(r"([#%&_{}$])", r"\\\1", s).replace(chr(167), r"\S{}")


def math(s: str) -> str:
    s = re.sub(r"\\begin\{split\}", r"\\begin{aligned}", s)
    s = re.sub(r"\\end\{split\}", r"\\end{aligned}", s)
    s = re.sub(r"\\bf\s*1\b", r"\\mathbf{1}", s)
    s = re.sub(r"\\cal\s*([A-Z])", r"\\mathcal{\1}", s)
    s = re.sub(r"\\rm\s+([a-zA-Z]+)", r"\\mathrm{\1}", s)
    return s.replace("–", r"\text{--}")


TOKEN = re.compile(
    r"\\\((.*?)\\\)|\[([^\]]+)\]\(([^)]+)\)|`([^`]+)`|\*\*(.+?)\*\*|(?<!\*)\*([^*]+)\*(?!\*)"
)


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")


def refid(section: str, dest: str = "") -> str:
    return "sec:" + section + (":" + dest if dest else "")


def inline(text: str) -> str:
    pieces = []
    pos = 0
    for m in TOKEN.finditer(text):
        pieces.append(clean(text[pos:m.start()]))
        eq, label, url, code, bold, ital = m.groups()
        if eq is not None:
            pieces.append("$" + math(eq) + "$")
        elif url:
            if url.startswith("http"):
                pieces.append(r"\href{" + url.replace("#", r"\#") + "}{" + inline(label) + "}")
            elif url == "source.md":
                pieces.append(r"\href{" + ATLAS + "}{" + inline(label) + "}")
            elif url == "review.md":
                pieces.append(clean(label))
            else:
                file, _, target = url.partition("#")
                section = Path(file).stem
                assert section in SECTIONS, url
                id_ = refid(section, target)
                if label == file:
                    pieces.append(r"Section~\ref{" + id_ + "}")
                else:
                    pieces.append(r"\hyperref[" + id_ + "]{" + inline(label) + "}")
        elif code:
            pieces.append(r"{\small\nolinkurl{" + code + "}}")
        elif bold:
            pieces.append(r"\textbf{" + inline(bold) + "}")
        else:
            pieces.append(r"\emph{" + inline(ital) + "}")
        pos = m.end()
    pieces.append(clean(text[pos:]))
    return "".join(pieces)


def selected_source(name: str) -> str:
    raw = (ROOT / f"{name}.md").read_text()
    # The proof needs the relative kernel estimates and the basic neutral estimates.
    if name == "domain":
        raw = raw.split("### Packet convergence and a sufficient hypothesis")[0]
        raw = raw.replace(" The finite-moment reduction at the end of this file is an optional consequence under (1).", "")
    elif name == "neutral":
        raw = raw.split("## A refinement with individually small photon")[0]
        raw = raw.split("There is also a gain without a subset condition")[0] + "## Causal representation" + raw.split("## Causal representation", 1)[1]
        raw = raw.split("## Gain in the worst component")[0] + "## Integral over the full" + raw.split("## Integral over the full", 1)[1]
    elif name == "photon-norm":
        raw = raw.replace("as in (19) of [the neutral proof](neutral.md#ward-projection-for-the-low-part)", "by integration by parts in that current variable")
    elif name == "proof":
        raw = raw.replace("The [source comparison](source.md) and [review record](review.md)", "The accompanying source comparison and review record")
    return raw


def tex_section(name: str, text: str) -> str:
    out = [r"\partbreak" if name not in {"proof", "reference"} else r"\clearpage", r"\shorttitle{" + SECTIONS[name] + "}"]
    lines = iter(text.splitlines())
    env = None
    theorem = None

    def close_list():
        nonlocal env
        if env:
            out.append(r"\end{" + env + "}")
            env = None

    def close_theorem():
        nonlocal theorem
        if theorem:
            out.append(r"\end{" + theorem + "}")
            theorem = None

    for full in lines:
        txt = full.strip()
        if not txt:
            continue
        if txt == r"\[":
            group = []
            for row in lines:
                if row.strip() == r"\]":
                    break
                group.append(row)
            else:
                raise ValueError(f"Unclosed display in {name}")
            d = "\n".join(group)
            tags = re.findall(r"\\tag\{[^}]*\}", d)
            assert len(tags) <= 1
            d = re.sub(r"\\tag\{[^}]*\}", "", d).strip()
            out.extend([r"\begin{equation*}", r"\mdmath{", math(d), "}" + "".join(tags), r"\end{equation*}"])
            continue
        h = re.match(r"^(#{1,3}) (.*)", txt)
        item = re.match(r"^(\*|\d+\.) (.*)", txt)
        if item:
            kind = "itemize" if item[1] == "*" else "enumerate"
            if env != kind:
                close_list()
                out.append(r"\begin{" + kind + "}")
                env = kind
            out.append(r"\item " + inline(item[2]))
            continue
        if env and (not full.startswith("  ") or h):
            close_list()
        if h:
            close_theorem()
            count = len(h[1])
            title = h[2]
            short = re.sub(r"\\\(.*?\\\)", "inverse scale", title)
            id_ = refid(name, slug(title) if count > 1 else "")
            cmd = "sub" * (count - 1) + "section"
            out.append("\\" + cmd + "[" + clean(short) + "]{" + inline(title) + r"}\label{" + id_ + "}")
        elif txt.startswith("**Theorem.**"):
            close_theorem()
            theorem = "theorem"
            out.append(r"\begin{theorem}" + inline(txt[len("**Theorem.**"):].strip()))
        else:
            if theorem and (txt.startswith("The central quantitative") or txt.startswith("The quantitative estimate below") or txt.startswith("The leading kernel")):
                close_theorem()
            out.extend([inline(txt), ""])
    close_list()
    close_theorem()
    return "\n".join(out)


def build():
    TMP.mkdir(parents=True, exist_ok=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join(tex_section(name, selected_source(name)) for name in SECTIONS)
    (TMP / "body.tex").write_text(body + "\n")
    shutil.copyfile(ROOT / "article.tex", TMP / "proof.tex")
    edition = hashlib.sha256(body.encode()).hexdigest()[:10]
    cover(TMP / "front.pdf", edition)
    with (TMP / "compile.txt").open("w") as f:
        result = subprocess.run(
            ["latexmk", "-pdf", "-outdir=.aux", "-auxdir=.aux", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "proof.tex"],
            cwd=TMP, stdout=f, stderr=subprocess.STDOUT,
            env={**os.environ, "SOURCE_DATE_EPOCH": "1797033600", "FORCE_SOURCE_DATE": "1"},
        )
    if result.returncode:
        print("\n".join((TMP / "compile.txt").read_text().splitlines()[-48:]))
        raise SystemExit(result.returncode)
    texout = TMP / ".aux"
    log = (texout / "proof.log").read_text(errors="replace")
    for msg in re.findall(r"(?m)^.*(?:Overfull|undefined|multiply defined|Missing character|Warning:.*destination).*$", log):
        print(msg)
    pdf = PdfReader(str(texout / "proof.pdf"))
    content = "\n".join(p.extract_text() for p in pdf.pages)
    for key in ("Schwartz", "Krein", "BRST", "(P6)", "(V7)"):
        assert key in content, key
    for err in ("undefined references", "LaTeX Error", "multiply defined", "Missing character", "Overfull"):
        if err in log:
            raise ValueError(f"Inspect TeX diagnostics for {err}")
    if "??" in content:
        raise ValueError("Unresolved reference")
    print(f"{len(pdf.pages)} pages, reading edition {edition}, {len(content)} extracted characters")
    shutil.copyfile(texout / "proof.pdf", OUT)


if __name__ == "__main__":
    build()
