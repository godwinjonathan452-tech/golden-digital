# GOLDEN DIGITAL — Decision Record

Chronological log of project decisions. **Only the founder resolves OPEN items.**
An AI or agent may record a recommendation, never a decision.

Format: date · decision · context · who decided · status.

---

## Open — awaiting founder decision

### D-001 · Definition of "one AI use"

**Status:** OPEN · **Raised:** 27 Nov 2026 · **Blocks:** credit ledger (GD-105), pricing, free-tier promise

v5.0 §6 and §4 both approve "five free successful uses", but neither defines
what one use is. The definition determines whether the free tier costs
fractions of a cent (text draft) or several dollars (video ad).

**Options**
| Option | Free-tier cost exposure | Notes |
|---|---|---|
| A. One use = one generation request, any feature | High | Simple, but a free video ad can cost more than a month of hosting |
| B. Cost-weighted uses (text = 1, image = 5, video = 20) | Low | Fair to the founder; harder to explain |
| C. Free tier limited to the free pipeline (stock footage + Piper + Whisper); generative features paid only | **Lowest** | Preserves the "5 free" promise at $0 marginal cost |
| D. Free tier = 5 uses on any feature, but each use capped at a hard provider cost | Medium | Requires per-job cost caps |

**Recommendation:** C now, with B as the model once paid features exist.

---

### D-002 · Revenue model

**Status:** OPEN · **Raised:** 27 Nov 2026 · **Blocks:** GD-102, marketplace commission design, Phase 4

v5.0 §6 lists possibilities (subscriptions, credits, marketplace commission,
enterprise, API fees, creator fees, managed campaigns) without choosing.
Downstream design (checkout, payouts, Shield dispute rules) depends on this.

---

### D-003 · Supported countries, payment providers, tax handling

**Status:** OPEN · **Raised:** 27 Nov 2026 · **Blocks:** GD-094, GD-095, Phase 4

Requires legal and tax advice. Cannot be resolved by an agent.

---

### D-004 · GitHub Pages source change

**Status:** **RESOLVED 28 Nov 2026** — founder changed Settings → Pages →
Source to **"GitHub Actions"** · **Raised:** 27 Nov 2026 · **Unblocks:** P-4,
SEC-01, SEC-02, merge of `site/`

**Decision taken:** Pages now deploys from the workflow, not from the branch.

**Verified after the change** (28 Nov 2026): Pages API reports
`build_type: workflow`, `status: built`; the live URL answers HTTP 200 with the
previous content; the newest deployment is `3e3416d`, which is `main`.

**Consequence still open:** `main`'s own `static.yml` publishes `path: '.'`, so
a push to `main` today would publish the whole repository — including
`docs/` and `agents/`, which answer HTTP 200 right now. The merge of
`agent/overnight-hardening` replaces that workflow with the `./site` version and
closes the gap. **Until that merge lands, do not push to `main`.**

---

### D-007 · An inline favicon, and unfinished code out of the published site

**Status:** **DECIDED 29 Nov 2026** · **Applies:** `site/index.html`, `src/`

**Favicon.** The site declared no icon, so every browser requested
`/favicon.ico` and logged a 404. Fixed with one `<link rel="icon">` carrying an
inline SVG data URI: dark rounded square, gold border, gold "G", matching the
`.brand-mark` style. No new file, no extra request, no design change.

**Orphan file.** `golden-core.js` was published but loaded by nothing. It is
*not* unnecessary — it is the GOLDEN CORE foundation named in the blueprint
(commit `b691a09`), GD-029 and `README.txt`, and the founding records call the
architecture behind it unrecovered. Deleting it would destroy approved project
content, so it moved to `src/golden-core.js`, byte for byte, with history
preserved. The published artifact now holds only code the page runs.

**When the core is wired into the interface**, move it back into `site/` and
load it from `index.html`; `tests/check_site.py :: site_scripts_all_referenced`
fails on any published script nothing references, so the move cannot be
forgotten or done silently.

---

### D-006 · Deployment is manual, not automatic

**Status:** **DECIDED 29 Nov 2026** — founder instruction · **Applies:** `.github/workflows/static.yml`

**Decision:** the Pages workflow runs only on `workflow_dispatch`. It has no
`push` trigger, so merging to `main` publishes nothing. A person must open
Actions → "Deploy static content to Pages" → Run workflow on `main`.

**Why:** with the Pages source set to GitHub Actions, a merge and a public
release had become the same action with no review step in between. The founder
wants the option to merge reviewed code without publishing it.

**Second guard:** the deploy job carries `if: github.ref == 'refs/heads/main'`.
A manual run started from a feature branch is skipped, so unreviewed code
cannot reach the live site.

**How to publish:** Actions → Deploy static content to Pages → Run workflow →
branch `main` → Run. Nothing else publishes.

**How to revert:** add the `push: branches: ["main"]` trigger back, and record
that reversal here. `tests/check_site.py :: deploy_triggers_manual_only` fails
if a push trigger reappears without this decision changing.

**Caveat:** the gate protects `main` only after this branch merges. Until then
`main` still carries the push-triggered workflow, so a push to `main` would
deploy.

---

### D-005 · Language list for GOLDEN TRANSLATE

**Status:** OPEN · **Raised:** 27 Nov 2026 · **Blocks:** GD-037a

Hausa, Yoruba, Igbo, Nigerian Pidgin and Swahili are named in earlier records.
The full supported list is not recoverable from the repository.

---

## Decided — recorded from founder-approved documents

### D-100 · All founder ideas and accepted assistant proposals are approved scope

**Decided:** founder, v5.0 §0 · **Recorded:** 27 Nov 2026

No downgrade of assistant-originated suggestions. Approved scope is independent
of implementation status.

### D-101 · GOLDEN DIGITAL remains the product name

**Decided:** founder, v5.0 §0/§1 · **Recorded:** 27 Nov 2026

GOLDEN WORLD INTELLIGENCE NETWORK / GOLDEN WORLD OS is a long-term umbrella
concept only; it does not rename the product.

### D-102 · Video Studio must produce real video with voice and sound

**Decided:** founder, v5.0 §5 · **Recorded:** 27 Nov 2026

The canvas animation is explicitly a prototype, not the agreed product.

### D-103 · Never expose service-role or paid AI keys in browser code

**Decided:** founder, v5.0 §7/§10 · **Recorded:** 27 Nov 2026

Absolute rule; verified compliant as of 27 Nov 2026.

### D-104 · No merge, deploy or spend without founder approval

**Decided:** founder, v5.0 §0/§10/§14 · **Recorded:** 27 Nov 2026

### D-105 · Preserve the existing site and all working features

**Decided:** founder, v5.0 §9/§10 · **Recorded:** 27 Nov 2026

### D-106 · 50 seats are a design target, not evidence of running agents

**Decided:** founder, v5.0 §2/§3 · **Recorded:** 27 Nov 2026

### D-107 · Phase order: Video Studio before the secure foundation

**Decided:** founder, v5.0 §11 · **Recorded:** 27 Nov 2026

Execution note: from the founder approval rule and blueprint §11. The minimal
server-side key proxy is inside Phase 1; the full credit ledger remains Phase 2.

---

## Engineering decisions made during autonomous work (27 Nov 2026)

These are implementation choices within approved scope, recorded for review.
None changes product behaviour, scope or cost.

### E-01 · Test suite written in Python + Node rather than adding a framework

**Why:** zero new runtime dependencies for the product; runs anywhere the repo
does; no build step introduced. Reversible if the founder prefers Playwright.

### E-02 · Branch `agent/overnight-hardening` created from `agent/pages-publishing-safety`

**Why:** the site files already live in `site/` there; branching from `main`
would have duplicated the same file edits in two places and guaranteed later
conflicts.

**Consequence:** this branch is stacked. It should be merged **after** the
publishing branch, or both together once Pages is switched to GitHub Actions.

### E-03 · Canvas text fitting implemented locally rather than pulled from a library

**Why:** the page has no build step. A dependency-free helper keeps the site
static, offline-capable and free.

### E-04 · No new product features added overnight

**Why:** the founder authorised bug fixes and documentation, not product scope.
Items such as auth UI, credits and AI provider integration are recorded as work
to schedule, not implemented unilaterally.

### E-05 · Supabase CDN script pinned to an exact version with SRI

**Decision:** `@supabase/supabase-js` is pinned to `2.119.2` and carries a
`sha384` `integrity` hash with `crossorigin="anonymous"`.

**Why:** the floating `@2` tag let the CDN decide which code ran on the site; a
tampered or accidentally broken release would execute in every visitor's
browser. An exact version plus SRI means the browser refuses anything that is
not byte-identical to what was reviewed.

**Cost of the choice:** upgrades are now manual. To bump:

1. Get the new version from `https://data.jsdelivr.com/v1/package/npm/@supabase/supabase-js`
2. `curl -sO https://cdn.jsdelivr.net/npm/@supabase/supabase-js@<version>/dist/umd/supabase.js`
3. `openssl dgst -sha384 -binary supabase.js | openssl base64 -A`
4. Update the URL and `integrity` in `site/index.html`
5. Load the page and confirm `window.supabase.createClient` exists before merging

**Guard:** `check_site.py :: cdn_scripts_pinned` fails CI if any external script
lacks an exact version or an `integrity` attribute.

**Risk accepted:** if jsDelivr ever drops a pinned version, the script stops
loading. The library is not yet used by any live feature, so the blast radius is
limited to future auth work.

