# strato-space / report

**Live site:** https://strato-space.github.io/report/
**PDF:** https://strato-space.github.io/report/fast-agent-year-in-review.pdf

An executive-brief style **Year in Review 2026** for the
[fast-agent](https://github.com/evalstate/fast-agent) project (January–December 2026):
Terminal-Bench receipts, MCP protocol leadership, card packs, Programmatic Tool
Calling, Herds & Herdr, ACP/A2A, the model catalog and the release story.

## How to publish (two options)

**Option A — one click, no Actions.** In the repository:
`Settings → Pages → Build and deployment → Source: Deploy from a branch`,
branch `main`, folder `/ (root)`. GitHub serves this repo's root directly —
`index.html` is the landing page. To also serve the PDF, upload
`fast-agent-year-in-review.pdf` once via the web UI (*Add file → Upload files*).

**Option B — full automation.** Add `.github/workflows/deploy-pages.yml`
(YAML below / in the chat), set `Settings → Pages → Source: GitHub Actions`.
Every push that touches `index.html` or `tools/` then re-renders the PDF
headlessly (Chromium + Google Fonts, folio digits in DM Mono via
`tools/stamp_pages.py`), compresses it and redeploys Pages with both files.

Other reports in this repo: see the `*.md` files at the root and the
`codex/` and `fast-agent/` directories.

*Independent community recap compiled from public data (GitHub, fast-agent.ai).
Not an official fast-agent publication.*
