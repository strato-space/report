# strato-space / report

**Live site:** https://strato-space.github.io/report/
**PDF:** https://strato-space.github.io/report/fast-agent-year-in-review.pdf

An executive-brief style **Year in Review 2026** for the
[fast-agent](https://github.com/evalstate/fast-agent) project (January–December 2026):
Terminal-Bench receipts, MCP protocol leadership, card packs, Programmatic Tool
Calling, Herds & Herdr, ACP/A2A, the model catalog and the release story.

## Layout

All report artifacts live under [`fast-agent/`](./fast-agent):

- `index.html` — the report source (720×1020 px pages; self-hosted brand fonts
  with a Google Fonts CDN fallback for when `fonts/` is absent)
- `fast-agent-year-in-review.pdf` — the printed report (cover + 11 numbered
  body pages + closing page; folios in DM Mono, cover and closing unnumbered)
- `cover-preview.jpg` — page 1 rendered as a JPEG
- `fonts/` — OFL brand fonts (Fraunces, Figtree, DM Mono, Ultra) + `fonts.css`
- `tools/` — the print pipeline:
  `fetch_fonts_ci.py` → `print_pdf.py` (Chromium) → `stamp_pages.py` (folios)
- `fast-agent.ai Authoritative Articles & Blog Posts.docx` — source research

## Publishing

`.github/workflows/deploy-pages.yml` builds and deploys automatically: every
push touching `fast-agent/**` re-fetches the fonts as deterministic TTFs,
re-renders the PDF headlessly (Chromium), stamps page numbers, compresses it
with qpdf, renders the cover preview, commits the generated artifacts back to
this repo, and redeploys GitHub Pages from `fast-agent/_site`. Manual runs:
*Actions → Build and deploy the Year in Review → Run workflow*.

Other reports in this repo: see the `*.md` files at the root and the `codex/`
directory.

*Independent community recap compiled from public data (GitHub, fast-agent.ai).
Not an official fast-agent publication.*
