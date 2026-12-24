#!/usr/bin/env python3
"""Fetch the fast-agent brand fonts (Google Fonts, OFL) and store them as TTFs.

Google Fonts serves static per-weight instances as WOFF2 through the css2 API;
fontTools converts them to plain TTF so both Chromium (PDF print) and reportlab
(page-number stamp) consume the same deterministic files.

The self-hosted fonts/ folder lets index.html print identically offline and on
CI; the deployed site keeps the Google Fonts CDN fallback when fonts/ is absent.
"""
import io
import pathlib
import re
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

FONTS = {
    "DMMono400.ttf": "https://fonts.googleapis.com/css2?family=DM+Mono:wght@400",
    "DMMono500.ttf": "https://fonts.googleapis.com/css2?family=DM+Mono:wght@500",
    "Figtree400.ttf": "https://fonts.googleapis.com/css2?family=Figtree:wght@400",
    "Figtree500.ttf": "https://fonts.googleapis.com/css2?family=Figtree:wght@500",
    "Figtree700.ttf": "https://fonts.googleapis.com/css2?family=Figtree:wght@700",
    "Figtree800.ttf": "https://fonts.googleapis.com/css2?family=Figtree:wght@800",
    "Fraunces600.ttf": "https://fonts.googleapis.com/css2?family=Fraunces:wght@600",
    "Fraunces900.ttf": "https://fonts.googleapis.com/css2?family=Fraunces:wght@900",
    "Ultra400.ttf": "https://fonts.googleapis.com/css2?family=Ultra",
}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def main() -> None:
    from fontTools.ttLib import TTFont

    fonts_dir = pathlib.Path(__file__).resolve().parent.parent / "fonts"
    fonts_dir.mkdir(exist_ok=True)

    for name, css_url in sorted(FONTS.items()):
        target = fonts_dir / name
        if target.exists() and target.stat().st_size > 1000:
            print(f"{name}: cached ({target.stat().st_size} bytes)")
            continue
        css = fetch(css_url).decode()
        woff2_url = re.search(r"https://fonts\.gstatic\.com/[^)]+", css).group(0)
        data = fetch(woff2_url)
        font = TTFont(io.BytesIO(data))
        font.flavor = None  # WOFF2 -> plain TTF
        font.save(target)
        print(f"{name}: {target.stat().st_size} bytes (woff2 kit {len(data)} bytes)")


main()
