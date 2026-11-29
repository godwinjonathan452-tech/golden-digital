# AGENTS.md — GOLDEN DIGITAL project memory

Read this file completely before doing anything in this repository.
It is the always-loaded context for every human and AI contributor.

**Project:** GOLDEN DIGITAL — a global digital ecosystem for business promotion,
AI marketing and marketplace commerce.
**Founder and final authority:** Godwin Jonathan.
**Repository:** `godwinjonathan452-tech/golden-digital`
**Live site:** https://godwinjonathan452-tech.github.io/golden-digital/

---

## 1. Hard rules (never break these)

1. **The founder decides.** Agents may prepare and recommend; they may not
   merge, deploy, spend money, contact third parties, suspend users, change
   scope or change pricing.
2. **Never break the live site.** It is serving real visitors today.
3. **Never delete or replace working features.** Improve in place.
4. **Never commit secrets.** No service-role keys, paid AI keys, private keys,
   passwords or personal data. The browser must never hold a paid key.
5. **Never claim unverified work.** If you did not run it, say UNVERIFIED.
6. **Never invent history or missing decisions.** Use
   `docs/HISTORICAL_RECOVERY_REGISTER.md` and `docs/DECISIONS.md`.
7. **No paid service without written founder approval** in `docs/DECISIONS.md`.
8. **Automated flags are not proof.** Human review before permanent action.
9. **Preserve approved scope.** Nothing approved may be removed or narrowed
   without founder approval, even if it looks unnecessary.

## 2. Repository layout

```
site/                     ← the ONLY published directory
  index.html              entire page (inline <style> and <script> in body)
  styles.css              base styles (minified)
  app.js                  nav, Marketing Studio, Creative Director injection
  auth.js                 Supabase auth handlers — NOT wired to any UI yet
src/                      unpublished code that nothing runs yet
  golden-core.js          GOLDEN CORE classifier v0.1 — kept out of site/ deliberately
.github/
  workflows/static.yml    Pages deploy (artifact path ./site)
  ISSUE_TEMPLATE/task.yml task schema for the shared registry
agents/
  chief-ai-manager.md     role specification (agent NOT built)
  GACOS.md                coordination architecture
  roster.md               the 50 seats
docs/
  PROJECT_MASTER_REGISTER.md      every approved item + status
  ROADMAP.md                      phases and current position
  SECURITY_REGISTER.md            risks, controls, secret posture
  TEST_REGISTER.md                every verification and its evidence
  DECISIONS.md                    open + decided items
  HISTORICAL_RECOVERY_REGISTER.md unrecovered requirements
  GOLDEN_AI_HEADQUARTERS.md       v4.0 workforce blueprint
tests/
  check_site.py           14 static checks
  check_canvas_text.js    7 canvas layout checks
GOLDEN_MASTER_BLUEPRINT.md  v4.0 product blueprint
GOLDEN_CHANGELOG.md         history (10-field entry format)
```

`GOLDEN_DIGITAL_Master_Blueprint_v5.0.pdf/.docx` (if present) is the primary
reference and is **not currently tracked in git**.

## 3. Commands

```bash
# tests (run before every commit)
python3 tests/check_site.py
node tests/check_canvas_text.js

# local preview (from site/)
cd site && python3 -m http.server 8899
```

There is no build step, no package manager, no bundler. Keep it that way unless
the founder approves a change.

## 4. Conventions

- Static HTML/CSS/JS only. No frameworks, no build tooling.
- All asset paths must be **relative** — the site is served from a subpath
  (`/golden-digital/`). Never use root-absolute `/foo` paths.
- Escape any user-supplied text before inserting into HTML. `app.js` uses
  `textContent` and `escapeHTML()` — keep that discipline.
- Canvas text must go through `drawFittedText()` so it cannot overflow.
- New features go in `site/` only if they are public; internal material stays
  outside `site/` so it is never published.
- Commits: one logical change, explain why, state what was verified.

## 5. Current state (27 Nov 2026)

| Area | State |
|---|---|
| Landing page | Deployed and working |
| Marketing Studio | Working template generator (no AI) |
| Creative Director | Working rule-based adviser |
| Video Studio | Prototype — silent 8s WebM, desktop only |
| Authentication | **Non-functional** — code exists, no UI |
| GOLDEN CORE | Orphan file, not loaded |
| Backend | None in this repository |
| Agents | **0 of 50 active**; 1 specification |
| Tests | 21 automated checks passing |

**Deployment state (28 Nov 2026):** the founder switched Pages → Source to
**GitHub Actions**, so `build_type` is now `workflow` and the live site is
served from the last successful deployment (`3e3416d`, i.e. `main`). Nothing on
this branch is published until it merges.

**Live gap:** `main`'s `static.yml` still uploads `path: '.'`, so pushing to
`main` before the merge publishes the whole repository, including `docs/` and
`agents/` (both currently answer HTTP 200). Merging
`agent/overnight-hardening` swaps that workflow for the `./site` version. Do not
push to `main` until then. See `docs/SECURITY_REGISTER.md` SEC-01 and
`docs/DECISIONS.md` D-004.

**Publishing is manual** (`docs/DECISIONS.md` D-006). Once the branch merges,
nothing publishes on merge. To release: Actions → "Deploy static content to
Pages" → Run workflow → `main`. An agent must never start that run without
explicit founder approval; it is the step that changes the public website.

## 6. Before you start work

1. Read this file.
2. Read `docs/PROJECT_MASTER_REGISTER.md` — is the thing you want to build
   already recorded, approved, or explicitly undecided?
3. Read `docs/DECISIONS.md` — do you need a founder decision first?
4. Check `docs/SECURITY_REGISTER.md` for the risk you might be touching.
5. Run the test suite to confirm a clean baseline.
6. Work on a branch. Never commit to `main`.

## 7. When you finish work

Report: date, goal, decisions taken, files changed, branch and commit,
what was implemented, tests run and their real results, deployment state
(none, unless approved), costs incurred (none, unless approved), risks,
and the single safest next step.

## 8. Operational notes learned the hard way

- **Browser caching hides local edits.** `python3 -m http.server` sends
  validators, and the verification browser will happily reuse an old `app.js`
  or `styles.css` after you change it. A `?v=2` on the page URL busts only the
  document. Serve on a *new port* (new origin) when you must be certain the
  browser fetched what you just wrote. This produced a false "fix did not work"
  conclusion once; do not trust a screenshot taken from a stale origin.
- **Pushing needs an explicit credential helper here.**
  `git -c credential.helper='!f() { echo username=x-access-token; echo password=$GITHUB_TOKEN; }; f' push`
  Avoid putting the token in the remote URL, which would persist it in
  `.git/config`.
- **Tests must exercise the real files.** `check_canvas_text.js` and
  `check_narration.js` read functions out of `site/index.html` and
  `site/app.js` at run time. Keep that property; a copied implementation proves
  nothing.
- **The suite is stdlib-only.** `check_site.py` uses `html.parser` and `re`,
  not BeautifulSoup. Do not add a dependency for a check.
- **Third-party scripts are pinned.** See `docs/DECISIONS.md` E-05 for the
  five-step bump procedure; `cdn_scripts_pinned` fails CI if you forget.
- **Never advertise an unbuilt feature.** The page labels unbuilt areas
  PLANNED for a reason; the register codes (DV/TV/PI/INT/ANI) exist so status
  claims stay honest.
