# GOLDEN DIGITAL — Test Register

Every verification claim in `PROJECT_MASTER_REGISTER.md` must be traceable
to an entry here. Results are recorded as observed, including failures.

**Session:** 27 Nov 2026 (overnight hardening)

---

## 1. How to run the suite

```bash
python3 tests/check_site.py        # 14 static checks, exits 0 on success
node tests/check_canvas_text.js    # 7 canvas text layout checks
```

Requirements: `python3`, `pyyaml`, `node` (JS checks skip cleanly without node).

---

## 2. Automated results

### T-001 — `tests/check_site.py`, baseline before any fix

| | |
|---|---|
| Date | 27 Nov 2026 |
| Commit | `a2b5f66` |
| Command | `python3 tests/check_site.py` |
| Result | **12/14 passed, exit 1** |
| Failures | `menu_toggle_class_correct`: `class=['men','u-toggle']`; `canvas_text_fitting_present`: no `measureText` |

Purpose: prove the two reported bugs existed before the fixes.

### T-002 — `tests/check_site.py`, after header fix

| | |
|---|---|
| Date | 27 Nov 2026 |
| Commit | working tree after `3f6070a` |
| Result | **13/14 passed** — only canvas check failing |

### T-003 — `tests/check_site.py`, after canvas fix

| | |
|---|---|
| Date | 27 Nov 2026 |
| Commit | `b456261` |
| Result | **14/14 passed, exit 0** |

Checks covered: HTML parses (191 tags) · no duplicate IDs · all local assets
exist · no root-absolute paths · all in-page anchors resolve · all JS files
parse (`node --check`) · stylesheet has ≥2 media queries · workflow publishes
`./site` only · workflow triggers only on `main` · no secret patterns in
`site/` · no source maps or `.env` published · internal docs not inside
`site/` · header class correct · canvas fitting present.

### T-004 — `tests/check_canvas_text.js`

| | |
|---|---|
| Date | 27 Nov 2026 |
| Commit | `b456261` |
| Result | **7/7 passed, exit 0** |

Executes the real `wrapLines` / `fitLines` / `drawFittedText` functions read
from `site/index.html` at run time, against a stub 2D context:

1. long description wraps within width — pass
2. single oversized word is split — pass
3. short text stays on one line — pass
4. `fitLines` caps lines and adds ellipsis — pass
5. `drawFittedText` never exceeds maxWidth or maxLines — pass
6. multi-line text grows upward from the given baseline — pass
7. price text shrinks to fit the 380px badge — pass

---

## 3. Manual verification

### T-010 — Published-scope isolation (local server)

| | |
|---|---|
| Method | `python3 -m http.server` rooted at `site/` |
| Result | `index.html`, `styles.css`, `app.js`, `auth.js`, `golden-core.js` all **200** |
| Result | `GOLDEN_MASTER_BLUEPRINT.md`, `agents/chief-ai-manager.md`, `docs/GOLDEN_AI_HEADQUARTERS.md`, `README.txt` all **404** |

### T-011 — Browser render, desktop (Chromium)

| | |
|---|---|
| Method | local server, desktop viewport screenshot |
| Result | Header shows brand + nav + "Get started"; **hamburger no longer visible** (regression fixed) |
| Result | Hero, stats, features, Marketing Studio, Marketplace preview, About, footer all render |

### T-012 — Video Studio render after canvas change

| | |
|---|---|
| Method | navigated to `#video-studio`, screenshot |
| Result | Section renders with photo input, name, price, description, contact, CREATE button |
| Result | Creative Director panel present with DIRECT button — `app.js` injection still working |
| Result | No JavaScript errors observed; page title intact |

### T-013 — Secret scan across full history

| | |
|---|---|
| Method | `git grep` over all revisions for service-role keys, private keys, `sk-`, AWS keys |
| Result | **No matches** |

### T-014 — Workflow run history (live repository)

| | |
|---|---|
| Method | GitHub Actions API |
| Result | Latest `Deploy static content to Pages` run (commit `3e3416d`) **failed at step 5, Deploy to GitHub Pages** |
| Result | Parallel `pages build and deployment` run **succeeded** — legacy branch build |
| Consequence | Recorded as SEC-01/SEC-02; site is live via the legacy builder, not the workflow |

---

### T-005 — `tests/check_site.py`, extended suite (final overnight run)

| | |
|---|---|
| Date | 28 Nov 2026 |
| Commit | `67c8e68` + working tree changes |
| Result | **16/16 passed, exit 0** |
| Added checks | `all_yaml_parses` (every `.yml`/`.yaml` in the repo), `docs_registers_exist` (all 9 G0 documents present) |

Two further checks were added after the register work, so the suite grew from
14 to 16. Both the original 14 and the new 2 pass.

### T-006 — CI workflow added

| | |
|---|---|
| Date | 28 Nov 2026 |
| File | `.github/workflows/ci.yml` |
| Trigger | pull requests, pushes to any branch except `main`, manual |
| Steps | checkout → python 3.12 → install pyyaml → `check_site.py` → `check_canvas_text.js` → `check_narration.js` |
| Deploys | **No.** Uses `permissions: contents: read` and no secrets |
| Status | **VERIFIED in GitHub Actions** — run [46197451956](https://github.com/godwinjonathan452-tech/golden-digital/actions/runs/46197451956) on `agent/overnight-hardening`, conclusion `success`; all three test steps executed and passed |

### T-007 — `tests/check_narration.js`

| | |
|---|---|
| Date | 28 Nov 2026 |
| File | `tests/check_narration.js` (new) |
| Result | **7/7 passed, exit 0** |
| Method | Executes the real `asSentence()` from `site/app.js` with a stub `document` |

Covers: adds a full stop when missing · keeps existing `.` `?` `!` · trims
whitespace · returns empty for empty input · no sentence runs into the next.

### T-015 — Creative Director end-to-end (browser)

| | |
|---|---|
| Date | 28 Nov 2026 |
| Method | Filled name + description with no closing punctuation, clicked DIRECT MY ADVERTISEMENT |
| Result | Plan rendered: product, photo status, style (Lifestyle product advertisement), presenter, music, narration, 6-scene storyboard |
| Bug found | Narration read "...for every customer **Discover** the difference today" — missing sentence break when the description has no closing punctuation |
| Fix | `asSentence()` added; re-tested in browser: reads "...for every customer. Discover the difference today." ✅ |

### T-016 — Marketing Studio end-to-end + Copy button (browser)

| | |
|---|---|
| Date | 28 Nov 2026 |
| Method | Entered "Golden Crafts Lagos" and a description, clicked Create promotional draft, then Copy draft |
| Result | Draft rendered correctly with headline, description, CTA and three hashtags (`#GoldenCraftsLagos #ShopSmall #DiscoverLocal`) |
| Result | Copy button ran; the clipboard API is blocked in this environment, so the graceful fallback label "Select and copy the text above" appeared |
| Not verified | The actual clipboard write (needs a permissioned browser) — fallback path proven instead |

### T-017 — Accessibility changes (suite + browser)

| | |
|---|---|
| Date | 28 Nov 2026 |
| Changes | skip link to `#main`; `<main id="main">`; `role="img"` on the decorative hero visual; five video-studio labels associated with their inputs; `:focus-visible` outlines |
| Suite | `check_site.py` **18/18** including new `skip_link_present` and `labels_associated` (9 labels) |
| Browser | Clean-origin load: skip link hidden until focused, page layout unchanged |
| Method note | The first verification attempt showed the skip link unstyled — the browser had cached the old CSS. Re-tested on a fresh origin (port 8901) to force a real fetch |
| Still missing | Contrast audit, captions, screen-reader pass, keyboard-only walkthrough |

### T-018 — Photo memory cap, honest error text, inline script syntax

| | |
|---|---|
| Date | 28 Nov 2026 |
| Why | A 12-megapixel phone photo decodes to ~50 MB of bitmap memory; low-end Android tabs can be killed mid-generation |
| Change | `scaleToFit()` caps the long edge at 1600 px and re-draws oversized photos into an offscreen canvas before use; the blob URL is released once the copy exists |
| Change | Selecting a non-image now says whether the previous photo is still in use, instead of silently keeping it |
| Suite | `check_canvas_text.js` **12/12** — five new `scaleToFit` cases (landscape, portrait, small, exact cap, zero/sliver dimensions) executed against the real function read from `index.html` |
| Suite | `check_site.py` **20/20** — new `inline_js_parses`, which `node --check`s the inline Video Studio script that `js_syntax_ok` never covered |
| Browser | Smoke test on a clean origin: clicking CREATE with no photo shows "Please upload a product photo first.", proving the inline script loaded and wired without error |
| **Not verified** | The actual downscale of a real uploaded photo — the file picker cannot be driven in this environment. The maths is unit-tested; the four-line canvas copy is not executed end-to-end |

### T-019 — Pages platform verification after the source switch

| | |
|---|---|
| Date | 28 Nov 2026 |
| Trigger | Founder changed Settings → Pages → Source to "GitHub Actions" |
| Checked | `GET /repos/…/pages` → `build_type: workflow`, `status: built` (was `legacy`) |
| Checked | Latest deployment `8105875837`, sha `3e3416d`, created 27 Nov 09:05 UTC — `3e3416d` is `main` |
| Checked | Live URL `https://godwinjonathan452-tech.github.io/golden-digital/` → **HTTP 200**, title "GOLDEN DIGITAL — Grow beyond limits" |
| Checked | Workflows present: `ci.yml` (branch only), `static.yml`, dynamic `pages-build-deployment` |
| Finding | The live page contains **no** `wrapLines` and still loads `supabase-js@2`. None of tonight's fixes are deployed; the live site is the pre-fix build |
| Finding | `main`'s `static.yml` uploads `path: '.'`, so a push to `main` would publish the whole repo. Probed `/docs/GOLDEN_AI_HEADQUARTERS.md` and `/agents/chief-ai-manager.md` → **HTTP 200** |
| Conclusion | The platform change is in effect and the site still serves. Deploying the branch would be the first deployment of the new layout — **not done, waiting for approval** |

### T-020 — Manual deployment gate

| | |
|---|---|
| Date | 29 Nov 2026 |
| Requirement | Merging to `main` must not publish; deployment needs an explicit manual trigger |
| Change | `static.yml` triggers only on `workflow_dispatch`; the `push` trigger is gone; deploy job gains `if: github.ref == 'refs/heads/main'` |
| Check | `deploy_triggers_manual_only` — trigger block must be exactly `{workflow_dispatch}` and must not contain `push` |
| Check | `deploy_requires_main_ref` — the single `deploy` job must carry a `refs/heads/main` guard |
| Check | `workflow_publishes_site_only` — upload path is still `./site` (unchanged) |
| Mutation test | Re-adding `push: branches: ["main"]` → `deploy_triggers_manual_only` **FAILs** ("push trigger present: merging to main would publish automatically") |
| Mutation test | Deleting the `if:` guard → `deploy_requires_main_ref` **FAILs** ("deploy job has no main-only ref guard") |
| Suite | `check_site.py` **23/23** after restoring the file; canvas 12/12; narration 7/7 |
| **Not verified** | That GitHub skips the deploy on a merge — that needs a real merge to `main`, which is not allowed yet. The evidence is structural: the trigger block contains no `push` key, and GitHub only runs a workflow for the triggers it declares |
| **Not verified** | That `workflow_dispatch` succeeds end to end. Running it would publish the site, so it is the founder's call after merge |

### T-021 — Favicon and orphan-file fix

| | |
|---|---|
| Date | 29 Nov 2026 |
| Trigger | Pre-deployment audit findings: `/favicon.ico` 404 and an unreferenced published script |
| Change | `<link rel="icon">` with an inline SVG data URI in `site/index.html`; `site/golden-core.js` moved to `src/golden-core.js` |
| Check | `favicon_declared` — an icon link must exist; a data URI must be SVG, a file icon must exist on disk |
| Check | `site_scripts_all_referenced` — every `.js` in `site/` must be named in `index.html` |
| Check | `js_syntax_ok` extended to parse `src/*.js` too, so unpublished code cannot rot silently |
| Mutation test | Delete the icon link → `favicon_declared` **FAILs** ("no <link rel="icon"> — browsers fall back to /favicon.ico") |
| Mutation test | Copy `golden-core.js` back into `site/` → `site_scripts_all_referenced` **FAILs** ("unreferenced: ['golden-core.js']") |
| Browser test | Icon declared `rel=icon type=image/svg+xml`; rendered via `Image()` → 150×150, 5 657 gold px + 16 358 dark px (not blank) |
| Browser test | **`/favicon.ico` is no longer requested at all** (9 requests total, unchanged) |
| Browser test | 0 HTTP ≥400, 0 console errors/warnings, 0 browser log errors, 0 exceptions |
| Suite | `check_site.py` **25/25**; canvas 12/12; narration 7/7 |
| Content check | `git show origin/main:site/golden-core.js \| diff - src/golden-core.js` → identical, byte for byte |

---

## 4. Not tested (honest gaps)

| Area | Why | Status |
|---|---|---|
| Video export with a real photograph | No file-upload capability in the automated environment; manual export is desktop-only WebM | **UNVERIFIED** |
| Mobile layout at real device widths | No viewport emulation available in this session | **UNVERIFIED** — CSS inspected only |
| Supabase signup/login | No signup UI exists; would write to a live database | **NOT APPLICABLE** until UI is built |
| Cross-browser (Firefox/Safari) | Only Chromium available | **UNVERIFIED** |
| Accessibility conformance | No axe/Lighthouse run | **UNVERIFIED** |
| Load and performance | No load testing tooling | **UNVERIFIED** |

Each of these is a legitimate next task; none may be reported as passing.

---

## 5. Evidence policy

- A test entry records: date, commit, exact command, observed result.
- "Passed" requires the command to have actually run in this repository.
- Failures are recorded with their message, not summarised away.
- Checks that cannot run (missing tool) are recorded as **SKIPPED** or
  **UNVERIFIED**, never as passing.
