# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab>=4,<6", "pypdf>=5,<8"]
# ///
"""Build the review copy from this directory with uv run build.py."""
from pathlib import Path
from shutil import copy2
from subprocess import run

import reportlab
from pypdf import PdfReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
TMP = HERE.parent / "tmp" / "pdfs"
DEST = HERE / "pdf" / "proof.pdf"


def dependency_diagram():
    """A compact vector diagram for the reading guide."""
    TMP.mkdir(exist_ok=True, parents=True)
    fonts = Path(reportlab.__file__).parent / "fonts"
    pdfmetrics.registerFont(TTFont("Vera", str(fonts / "Vera.ttf")))
    pdfmetrics.registerFont(TTFont("VeraBold", str(fonts / "VeraBd.ttf")))
    pen = Canvas(str(TMP / "dependency.pdf"), pagesize=(475, 181),
                 initialFontName="Vera", invariant=True)
    pen.setTitle("Dependency of the geometric and analytic arguments")
    navy, teal, grey = (HexColor(c) for c in ("#17324D", "#00695C", "#486077"))

    def rule(points):
        pen.setStrokeColor(grey)
        pen.setFillColor(grey)
        pen.setLineWidth(0.8)
        for a, b in zip(points, points[1:]):
            pen.line(*a, *b)
        x, y = points[-1]
        pen.line(x - 2.6, y + 3.8, x, y)
        pen.line(x + 2.6, y + 3.8, x, y)

    def block(x, y, width, label, title, is_teal=False):
        ink = teal if is_teal else navy
        pen.setFillColor(HexColor("#EBF5F2" if is_teal else "#F0F4F8"))
        pen.rect(x, y, width, 40, stroke=0, fill=1)
        pen.setFillColor(ink)
        pen.rect(x, y + 38.5, width, 1.5, stroke=0, fill=1)
        pen.setFont("Vera", 8.4)
        pen.drawCentredString(x + width / 2, y + 24, label)
        pen.setFont("VeraBold", 10.6)
        pen.drawCentredString(x + width / 2, y + 9, title)

    block(0, 140, 150, "SECTIONS 2-4, 7", "Ordinary sheaves")
    block(162.5, 140, 150, "SECTIONS 8-10", "Twisted sheaves")
    block(325, 140, 150, "SECTIONS 5-6, 11", "K3 and elliptic tests")
    rule([(75, 140), (75, 131), (107, 131), (107, 111)])
    rule([(237.5, 140), (237.5, 127), (153, 127), (153, 111)])
    rule([(400, 140), (400, 122), (197, 122), (197, 111)])
    block(22, 71, 213, "SECTION 12", "Horizontal reconstruction", True)
    block(258, 71, 195, "SECTIONS 13-14", "Vertical evaluation", True)
    rule([(128.5, 71), (128.5, 57), (192, 57), (192, 41)])
    rule([(355.5, 71), (355.5, 57), (283, 57), (283, 41)])
    block(108, 1, 259, "SECTION 15", "Flux formula and Fourier transformation")
    pen.showPage()
    pen.save()


def build():
    dependency_diagram()
    run(["latexmk", "-norc", "-pdf", "-halt-on-error", "-interaction=nonstopmode",
         "-outdir=../tmp/pdfs", "proof.tex"], cwd=HERE, check=True)
    log = (TMP / "proof.log").read_text(errors="replace")
    failures = ("There were undefined references", "There were multiply-defined labels",
                "Missing character:", "Overfull \\hbox", "Overfull \\vbox")
    if any(msg in log for msg in failures):
        raise SystemExit("Review TeX diagnostics in tmp/pdfs/proof.log")
    built = TMP / "proof.pdf"
    review = PdfReader(str(built))
    targets = review.named_destinations
    required = {f"section.{i}" for i in range(1, 16)}
    required.update(("theorem.1.1", "theorem.1.2", "theorem.12.1", "theorem.13.1"))
    if not review.outline or required.difference(targets):
        raise SystemExit("Incomplete outline or theorem destinations")
    page_count = len(review.pages)
    if any(not 0 <= review.get_destination_page_number(target) < page_count
           for target in targets.values()):
        raise SystemExit("Destination outside page range")
    internal = external = 0
    for number, page in enumerate(review.pages, start=1):
        for item in page.get("/Annots", []):
            action = item.get_object().get("/A", {})
            if action.get("/S") == "/GoTo":
                if action.get("/D") not in targets:
                    raise SystemExit(f"Missing PDF destination on page {number}")
                internal += 1
            if action.get("/S") == "/URI":
                if not action.get("/URI", "").startswith("https://"):
                    raise SystemExit(f"Unexpected link scheme on page {number}")
                external += 1
    print(f"Checked {internal} internal links and {external} external annotation schemes")
    DEST.parent.mkdir(exist_ok=True)
    copy2(built, DEST)
    print(f"Wrote {len(review.pages)} pages to {DEST}")


if __name__ == "__main__":
    build()
