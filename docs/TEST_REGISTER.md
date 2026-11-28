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

## 4. Not tested (honest gaps)

| Area | Why | Status |
|---|---|---|
| Video export with a real photograph | No file-upload capability in the automated environment; manual export is desktop-only WebM | **UNVERIFIED** |
| Clipboard copy button | Requires clipboard permission and a real click | **UNVERIFIED** |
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
