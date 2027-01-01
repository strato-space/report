# HANDOFF — oh-my-codex Year in Review (series kickoff)

**Series:** "Year in Review" executive briefs — one per project in the Codex / agent-ecosystem space. Sales-style, receipt-backed, self-published on GitHub Pages.
**Finished reference instance:** fast-agent → repo `strato-space/report`, folder [`fast-agent/`](https://github.com/strato-space/report/tree/main/fast-agent), live at https://strato-space.github.io/report/fast-agent/
**Next target:** **oh-my-codex** — repo https://github.com/Yeachan-Heo/oh-my-codex · site https://oh-my-codex.dev (visual style source)
**Deliver into:** `strato-space/report/oh-my-codex/` (branch `main`)
**Handoff mirror:** this file is also committed at https://raw.githubusercontent.com/strato-space/report/main/oh-my-codex/HANDOFF.md

> The new lane runs in a fresh session with no memory of the fast-agent work.
> This document is written to be self-sufficient — read it fully before writing anything.

---

## 0. Where everything lives

| What | Path |
|---|---|
| Reference report source (HTML — adapt this, same page machinery) | `/home/z/my-project/download/fast-agent-year-in-review/index.html` (also repo `fast-agent/index.html`) |
| Series fonts, OFL TTFs (Fraunces 600/900, Figtree 400–800, DM Mono 400/500, Ultra 400) + `fonts.css` | `/home/z/my-project/download/fast-agent-year-in-review/fonts/` (repo copies: `fast-agent/fonts/`) |
| Print pipeline scripts | `/home/z/my-project/scripts/print_pdf.py`, `/home/z/my-project/scripts/stamp_pages.py`, `/home/z/my-project/scripts/fetch_fonts_ci.py` (repo copies: `fast-agent/tools/`) |
| Design tokens (palette / typography / brand) | `/home/z/my-project/scripts/colors.css`, `typography.css`, `brand.css` |
| Deploy workflow for the fast-agent instance | repo `.github/workflows/deploy-pages.yml` |
| Root README conventions (links, disclaimer) | repo `README.md` |

GitHub write access is already connected (GitHub MCP tools, account `iqdoctor`).

## 1. Hard format rules (non-negotiable)

1. **One HTML source, one PDF per project.** `index.html` holds the whole report; the PDF is the printed artifact. No docx, no markdown as the final artifact.
2. **Page geometry:** CSS pages **720 × 1020 px** (renders to 540 × 765.12 pt PDF — this is the fast-agent spec). Print headlessly with Chromium via `print_pdf.py`. Every page carries its **own internal padding ≥ 56 px (~1.5 cm) on all four sides** — browser-default margins are forbidden. This exact mistake shipped in v1 (pages 2/3/8 hugged the edges) and had to be fixed; do not regress.
3. **Folios:** page numbers are stamped post-print by `stamp_pages.py`, not drawn in HTML. **Cover and closing page are unnumbered**; every page in between gets a folio in DM Mono.
4. **Length:** ≥ 11 numbered pages + unnumbered cover + unnumbered closing (fast-agent shipped 13 total). One topic = one page; no half-empty pages, no duplicated blocks.
5. **Typography (series identity):** Fraunces — wordmark and headlines; Figtree — body, UI, data; DM Mono — code, CLI, folios; Ultra — campaign bursts only. Body ≥ 16 px, disclaimers floor 12 px. Keep the scale steps from `typography.css` (12/14/16/20/24/34/48/64/96 px, line-heights 0.98 / 1.2 / 1.6). Re-skin the **palette** for oh-my-codex (§5), but keep the token-file structure (`colors.css` variable names) intact.
6. **Zero placeholders:** no `【…】`, `XXX`, `TODO`, `TBD`, lorem ipsum, "see above". Every number printed in the report must trace to a source listed in §3/§4.
7. No Markdown syntax leaking into the PDF (`**`, `#`, `|---|`), no raw emoji unless the site style clearly uses them.
8. **PDF metadata:** title `oh-my-codex - Year in Review 2026`; subject line describing scope (mirror the fast-agent metadata style).
9. **Compression & preview:** `qpdf --object-streams=generate --compress-streams=y` (target < 1.5 MB); render `cover-preview.jpg` = page 1 at 120 dpi, JPEG quality 88.

## 2. Voice rules (this is a SALES document)

- The first fast-agent draft was rejected as **"boring"** and rewritten from scratch. The bar: reads like a launch post, not a wiki.
- **Headlines are claims:** "LEADING THE MCP CHARGE" energy — loud, specific, verifiable. If a headline could appear on a README, make it louder.
- **Every claim rides on receipts:** concrete numbers, real command output, release dates, benchmark rows, file counts. No adjective-only sentences.
- Paragraphs 3–5 sentences, one punchy lead per page, hero stats set in big Fraunces numerals.
- Imperative CTAs with real commands in DM Mono: `npm install -g oh-my-codex`.
- **Never invent stats.** If a number cannot be sourced from the repo or the site, cut the sentence — do not round it up, do not "estimate".

## 3. Research protocol

1. **Repo first** (`Yeachan-Heo/oh-my-codex`): mine `README.md`, `CHANGELOG.md` (~474 KB — release-cadence receipts for the "year in releases" page), `RELEASE_BODY.md`, `ASTRA_EVAL_RESULTS.md` (benchmark receipts — the analog of fast-agent's Terminal-Bench section), `QUALITY_GATES_INTEGRATION_REPORT.md`, `COVERAGE.md`, `omx-capabilities.lock.json` (canonical capability list), `prompts/`, `skills/`, `docs/`, and the shipped CLI in `crates/` / `src/`.
2. **Then the site** https://oh-my-codex.dev — marketing hooks and the visual style source.
3. **Reconcile discrepancies before writing** (log in §4). Where site and README disagree, the shipped CLI in `crates/`/`src/` wins.
4. **Count things yourself:** skills = actual `SKILL.md` files under `skills/`; prompts = entries in `prompts/` or the lock file; MCP servers = lock file entries. Never trust a marketing number without a second source.

## 4. oh-my-codex brief — extracted accents (verified 2027-01-01)

**What it is:** a workflow / orchestration layer on top of OpenAI Codex CLI. Full site tagline: **"Your codex is not alone. Add hooks, agent teams, HUDs, and so much more."** Site subtitle: *"Multi-agent orchestration layer for OpenAI Codex CLI"*. README explainer line: *"Start Codex stronger, then let OMX add better prompts, workflows, and runtime help when the work grows."* Positioning: OMX does NOT replace Codex — Codex stays the execution engine, OMX adds roles, skills, state and runtime.

**Verified from the repo** (`omx-capabilities.lock.json`):
- **32 prompts** — analyst, api-reviewer, architect, build-fixer, code-reviewer, code-simplifier, critic, debugger, dependency-expert, designer, executor, explore, explore-harness, git-master, information-architect, performance-reviewer, planner, product-analyst, product-manager, qa-tester, quality-reviewer, quality-strategist, researcher, security-reviewer, style-reviewer, team-executor, team-orchestrator, test-engineer, ux-researcher, verifier, vision, writer.
- **6 MCP servers** — `code_intel`, `hermes`, `memory`, `state`, `trace`, `wiki` (persistent context, cross-session learning).
- **Canonical workflow commands:** `$plan`, `$ultragoal`, `$team`, `$code-review`, `$ultraqa` — "each independently, no fixed chain".
- **Staged pipeline (README):** `$deep-interview` (Socratic ambiguity clearance, resumable) → `$ralplan` (architecture + consensus) → `$ultragoal` (durable multi-goal execution, `.omx/ultragoal` ledger checkpoints) → `$team` (parallel lanes).
- **Team Mode:** `omx team <count>:<role> "task"`, `omx team status / resume / shutdown`; worktree-first parallel execution, tmux window discipline (leader's window, refuses foreign panes), `.omx/state/team/<team-id>/preflight-context.json` for resume after compaction.
- **Launch control (README):** `--direct`, `--tmux`, `--detached-tmux`, `--auto` (+ `OMX_LAUNCH_POLICY`; CLI flags win over env). Reasoning-effort modes `--high` / `--xhigh`; `madmax` is shorthand for Codex `--dangerously-bypass-approvals-and-sandbox`; `--worktree` for isolated dev environments.
- **Durable state model:** `.omx/` stores plans, logs, memory and mode tracking; standing directives in `.omx/project-memory.json`; project guidance via scoped `AGENTS.md`; `OMX_ROOT` isolation enables concurrent conversations with different state roots.
- **Research workflows:** `$best-practice-research` and `$autoresearch` with explicit research boundaries.
- **Platform & plugin system:** Team execution via tmux on macOS/Linux (psmux on Windows); plugin marketplace metadata in `.agents/plugins/marketplace.json`; setup supports project and user scopes.
- **Install:** `npm install -g oh-my-codex` (requires `@openai/codex`).
- **Integrations:** Discord, Telegram, OpenClaw, Hermes, Grokbot, gajae-way.
- **Site-only marketing numbers** (32 prompts / 25 skills / 6 MCP servers / `--yolo --high --xhigh --madmax`): 32 and 6 verify; the rest is in the discrepancy log below.

**Discrepancy log — resolve before a single line is written:**

| Item | Site says | README / lock says | Resolution |
|---|---|---|---|
| Skills count | 25 workflow skills | lock lists 2 (`ai-slop-cleaner`, `analyze`) | Count `SKILL.md` files under `skills/` in the repo; print the real number |
| Launch profiles | `--yolo`, `--high`, `--xhigh`, `--madmax` | `--direct`, `--tmux`, `--detached-tmux`, `--auto` | Check `crates/` / `src/` + `docs/`; the site may lead or lag the CLI |
| Pipeline stages | plan → prd → exec → verify → fix | `$deep-interview` → `$ralplan` → `$ultragoal` → `$team` | Use prompt names from `prompts/` (canonical) |

**Proposed page map** (cover + 11 numbered + closing — mirror the fast-agent structure):

1. Cover — *oh-my-codex · Year in Review 2026* + "Your codex is not alone."
2. The orchestration layer — why Codex "is not alone"; agent tiers by domain.
3. The specialist bench — 32 prompts as a verified grid.
4. Team Mode — worktree-first parallelism; `omx team` receipts.
5. The staged pipeline — `$deep-interview` → `$ralplan` → `$ultragoal` → `$team`; "no fixed chain".
6. Six MCP servers — memory, state, trace, wiki, hermes, code_intel; persistent context.
7. Workflow skills — verified count; `$`-syntax and keyword triggers.
8. Runtime control — launch profiles as actually shipped.
9. Notification fan-out — Discord, Telegram, OpenClaw, Hermes, Grokbot, gajae-way.
10. Quality receipts — ASTRA eval results + quality gates + coverage numbers.
11. The year in releases — CHANGELOG mining: version count, cadence, headline features.
12. Closing — "Start Codex stronger" + install CTA (unnumbered).

## 5. Visual direction

- **Style source:** https://oh-my-codex.dev — a clean, technical-documentation look. At build time lift its palette from the page: `curl -sL https://oh-my-codex.dev` and grep the inline/linked CSS for hex values (`rg -o '#[0-9a-fA-F]{3,8}'`). Map the found colors onto the existing token files (`colors.css` variable names stay, values swap).
- **Contrast discipline:** the fast-agent tokens carry accessibility notes (body text ≥ 4.5:1, "don't go lighter" comments) — keep the same discipline; a sales doc that fails contrast is a rejected doc.
- **Fonts stay the series identity** (Fraunces / Figtree / DM Mono / Ultra) unless the site's own font stack is clearly load-bearing; TTFs are already local (§0) and the Google-Fonts CDN fallback pattern from the fast-agent `index.html` works as-is.
- Keep the fast-agent page machinery: one `<section class="page">` per page, 720 × 1020 px, self-hosted `fonts/fonts.css`.
- **Site page-rhythm blueprint** (reuse as the report's rhythm): nav → hero (tagline + key metrics: 32 prompts / 25 skills / 6 MCP servers) → recommended workflow → latest release → detailed features → install → agent tiers by domain → skills table → integrations → footer. Mirror that arc in the report: hook page with big metrics, then one feature per page, closing with install CTA. The site uses emoji accents (🚀 ⚡ 🎯 🤝 🔌) — decide early whether the print edition inherits them (fast-agent edition kept the print clean) or translates them into Ultra-style campaign bursts.

## 6. Production steps (in order)

1. `mkdir -p /home/z/my-project/download/oh-my-codex/{fonts,tools}`; copy the OFL TTFs + `fonts.css` and the three tool scripts (`print_pdf.py`, `stamp_pages.py`, `fetch_fonts_ci.py`).
2. Re-skin `colors.css` / `typography.css` for oh-my-codex (§5); write `index.html` adapted from the fast-agent source (§4 page map).
3. Verify every accent in §4 against the repo **before** it enters the HTML; resolve the discrepancy log.
4. Run the pipeline: `print_pdf.py` → `stamp_pages.py` → qpdf compress → `cover-preview.jpg`.
5. **Visual check loop (mandatory):** `rm -rf /tmp/render && mkdir -p /tmp/render && pdftoppm -r 60 -jpeg -jpegopt quality=60 oh-my-codex-year-in-review.pdf /tmp/render/page`, then READ the rendered pages: margins not hugging edges, no overflow, no duplicated blocks, folios correct (none on first/last), no placeholders, no Markdown symbols. Fix the generator, regenerate, re-check. **Never deliver an unchecked PDF.**
6. **Push to `strato-space/report` (branch `main`) under `oh-my-codex/`:** `index.html`, `oh-my-codex-year-in-review.pdf`, `fonts/`, `tools/`, `cover-preview.jpg`, updated `HANDOFF.md` (status table), plus a new workflow `.github/workflows/deploy-oh-my-codex.yml` — clone of `deploy-pages.yml` with `paths: ["oh-my-codex/**", ".github/workflows/deploy-oh-my-codex.yml"]`, all build steps in `oh-my-codex/`, `_site` assembled from `oh-my-codex/`.
7. **Update the repo root `README.md`:** add the oh-my-codex live URL (https://strato-space.github.io/report/oh-my-codex/) and PDF link once deployed; keep the *"Independent community recap… not an official publication"* disclaimer pattern, reattributed to oh-my-codex (GitHub + oh-my-codex.dev).
8. Commit style: `docs: add oh-my-codex year-in-review …`, `ci: …` — same convention as the fast-agent history.

## 7. Kickoff prompt (paste as the new lane's first message)

```text
NEW LANE — oh-my-codex Year in Review 2026 (sales-style executive brief, English).
FIRST ACTION: read /home/z/my-project/download/oh-my-codex/HANDOFF-oh-my-codex.md
(mirror: https://raw.githubusercontent.com/strato-space/report/main/oh-my-codex/HANDOFF.md)
and follow it exactly: hard format rules (§1: 720x1020 px pages, Chromium print,
folios stamped — cover and closing unnumbered, >=56 px internal padding), voice
rules (§2: sales, receipt-backed, zero invented stats), the oh-my-codex accent
map + discrepancy log (§4 — verify skills count and launch profiles against the
repo before writing), production steps (§6) and the mandatory visual check loop.
Template & assets: /home/z/my-project/download/fast-agent-year-in-review/index.html,
fonts in /home/z/my-project/download/fast-agent-year-in-review/fonts/, tools
print_pdf.py / stamp_pages.py / fetch_fonts_ci.py in /home/z/my-project/scripts/.
Re-skin the palette from https://oh-my-codex.dev. Deliver to strato-space/report
under oh-my-codex/ (branch main) with .github/workflows/deploy-oh-my-codex.yml,
update HANDOFF.md status and the root README. GitHub write access is connected
(account iqdoctor). Report back with file links and the Pages URL.
```

## 8. Status

| Item | Status |
|---|---|
| fast-agent edition shipped (13 pp, folios, margins fixed, deployed) | DONE |
| Series handoff written (this doc) | DONE |
| oh-my-codex accents extracted + discrepancy log | DONE (§4) |
| Visual direction sourced from oh-my-codex.dev | DONE (§5) |
| oh-my-codex edition built, checked, pushed, deployed | PENDING — new lane |

---

*Series handoff prepared by the fast-agent lane. Facts in §4 verified against the public repo on 2027-01-01.*
