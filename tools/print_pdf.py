#!/usr/bin/env python3
"""Print index.html to PDF via headless Chromium (720x1020 px pages).

CI variant: paths are resolved relative to REPORT_BASE (default: cwd).
Document fonts come from Google Fonts (the self-hosted fonts/ folder is
optional); the folio stamp uses fonts/DMMono500.ttf when present.
"""
import asyncio
import os
import pathlib

BASE = pathlib.Path(os.environ.get("REPORT_BASE", pathlib.Path.cwd()))
SRC = BASE / "index.html"
PDF = BASE / "fast-agent-year-in-review.pdf"


async def main() -> None:
    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 720, "height": 1020})
        await page.goto(SRC.resolve().as_uri())
        # Give webfonts a moment to settle before printing.
        await page.wait_for_timeout(5000)
        await page.emulate_media(media="print")
        await page.pdf(
            path=str(PDF),
            width="720px",
            height="1020px",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        await browser.close()
    print(f"printed {PDF} ({PDF.stat().st_size} bytes)")


asyncio.run(main())
