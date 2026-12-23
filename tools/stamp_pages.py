#!/usr/bin/env python3
"""Stamp page numbers onto the printed Year in Review.

Cover (page 1) and the dark ending page (last) stay unnumbered; every page
in between gets a centered folio at the bottom margin, numbered 1..n-2.
CI variant: paths resolved relative to REPORT_BASE (default: cwd).
"""
import io
import os
import pathlib

from pypdf import PdfReader, PdfWriter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

BASE = pathlib.Path(os.environ.get("REPORT_BASE", pathlib.Path.cwd()))
SRC = BASE / "fast-agent-year-in-review.pdf"
FONT = BASE / "fonts" / "DMMono500.ttf"

reader = PdfReader(str(SRC))
n = len(reader.pages)
W = float(reader.pages[0].mediabox.width)
H = float(reader.pages[0].mediabox.height)

pdfmetrics.registerFont(TTFont("DMMono500", str(FONT)))

buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=(W, H))
for i in range(1, n + 1):
    if i != 1 and i != n:
        c.setFont("DMMono500", 12)
        c.setFillColorRGB(8 / 255, 44 / 255, 52 / 255)
        c.drawCentredString(W / 2, 24, str(i - 1))
    c.showPage()
c.save()
buf.seek(0)

overlay = PdfReader(buf)
writer = PdfWriter()
for i, page in enumerate(reader.pages):
    if i != 0 and i != n - 1:
        page.merge_page(overlay.pages[i])
    writer.add_page(page)

writer.add_metadata({
    "/Title": "fast-agent — Year in Review 2026",
    "/Author": "strato-space",
    "/Subject": "Executive brief: the open-source MCP harness year, receipts included",
    "/Creator": "Chromium print + pypdf stamp",
})
with open(SRC, "wb") as fh:
    writer.write(fh)

print(f"stamped pages 2..{n - 1} as 1..{n - 2}; cover and ending unnumbered, metadata set")
