# GOLDEN DIGITAL — Security Audit

**Classification:** Internal — Founder only (do not publish; this file sits outside `site/`)
**Audit type:** Read-only defensive review. No files were modified except this report. Nothing was merged, deployed, deleted or reconfigured.
**Auditor:** OpenHands agent acting for the founder
**Date:** 29 November 2026
**Repository state audited:** `main` @ `d6acc7e` (32 commits, complete history available locally)
**Live site state at audit time:** deployed `d6acc7e` via manual `workflow_dispatch` on 2026-11-29T05:11:10Z

---

## 0. How to read this report

Every claim is tagged with one of three statuses. Nothing is assumed.

| Tag | Meaning |
|---|---|
| **VERIFIED** | Reproduced by the auditor with a command, an API response, a file line reference or a browser test. Evidence is quoted. |
| **POTENTIAL** | A real weakness in design or configuration, but the impact depends on something not yet built (accounts, marketplace, payments, AI). Not exploitable today. |
| **NOT TESTABLE** | Could not be checked: missing credentials, missing permission, or the component does not exist. Never reported as safe. |

Severity follows blast radius × reachability today:

| Severity | Meaning |
|---|---|
| **CRITICAL** | Live exposure of secrets or personal data, or a working path to full platform compromise. |
| **HIGH** | Control that a serious business platform cannot ship without, or a broken trust boundary. |
| **MEDIUM** | Defence-in-depth gap that becomes serious when the next feature lands. |
| **LOW** | Hygiene, noise, or cosmetic risk. |

**Headline:** there is **no confirmed CRITICAL finding today**, because the platform currently has no working backend, no accounts, no payments and no user data. That is not reassurance — it is the reason the risk is low right now. Six HIGH findings are structural and will become critical the moment accounts and money are switched on.

| Severity | Count |
|---|---|
| CRITICAL | 0 confirmed (1 historical, now closed — see §3) |
| HIGH | 6 |
| MEDIUM | 10 |
| LOW | 10 |
| Verified-good controls | 14 |

---

## 1. What exists (attack surface inventory)

| Component | Reality verified | Lines / evidence |
|---|---|---|
| Static website | 4 published files: `index.html`, `styles.css`, `app.js`, `auth.js` | `git archive origin/main site` |
| Marketing Studio | Browser-only template generator, `textContent` output | `site/app.js:49–103` |
| GOLDEN VIDEO STUDIO | Canvas + `MediaRecorder` → WebM blob, client-side only | `site/index.html:262–660` |
| Creative Director | Rule-based plan generator, escaped `innerHTML` | `site/app.js:120–295` |
| Authentication | Supabase client, **no UI attached**, backend **does not exist** | `site/auth.js` |
| Database | **No schema, no migrations, no SQL, no Edge Functions in the repo** | 0 matches for `ai_credits`, `create table`, `policy` |
| Payments | None | 0 matches for `stripe`, `paystack`, `flutterwave`, `paypal` |
| AI services | None connected, no keys | 0 matches for `openai`, `anthropic`, `api.openai` |
| Server-side code | None. Zero backend, zero API, zero functions | — |
| CI/CD | 2 workflows: `ci.yml` (read-only checks), `static.yml` (manual deploy) | `.github/workflows/` |
| Third-party origins | 3: `cdn.jsdelivr.net`, `fonts.googleapis.com`, `fonts.gstatic.com` | browser network capture |
| Repository | Public, no licence, forking allowed, wiki enabled, 1 collaborator (admin) | GitHub API |

**Consequence:** the entire security surface today is (a) static content served by GitHub Pages, (b) two GitHub workflows, (c) one Supabase project reference that no longer resolves, (d) one repository with a single admin account. There is no server to break into. The real risk lives in the *next* build — which is exactly where the HIGH findings sit.

---

## 2. Verified-good controls (do not regress these)

These were actively tested, not taken on trust.

| # | Control | Evidence |
|---|---|---|
| G-1 | **No XSS sink reachable.** No `eval`, `new Function`, `document.write`, or unescaped interpolation. The two `innerHTML` writes escape every interpolated value, and Studio output uses `textContent`. | `site/app.js:137,163–175,256–292`; grep for sinks returns only those two, all interpolations wrapped in `escapeHTML()` |
| G-2 | **Dependency integrity is genuine.** `supabase-js` is pinned to `2.119.2` with SRI; the declared hash was recomputed from the served bundle and **matches**. | `sha384-A97u3Qnt…` declared vs computed → `MATCH`; `crossorigin="anonymous"` present |
| G-3 | **No secrets in 32-commit history.** Object-level scan of every blob: no `service_role`, no `sb_secret_`, no private-key block, no `sk-`, no GitHub PAT, no AWS key, no Slack token, no Stripe live key, no Google API key. | Blob scan across `git rev-list --objects --all` |
| G-4 | **No JWT exists anywhere in history** (so no legacy `service_role` JWT and no legacy anon JWT). The client key is the new-format `sb_publishable_…`. | JWT regex → 0 hits, role-claim decode → none |
| G-5 | **Workflows are least-privilege.** `contents: read` for CI; `contents: read` + `pages: write` + `id-token: write` only on the deploy job. | `.github/workflows/static.yml:14–17`, `ci.yml:12–13` |
| G-6 | **No workflow injection.** No `pull_request_target`, no `${{ github.event.* }}` interpolation into `run:`, no `curl \| bash`. | grep across `.github/workflows/` |
| G-7 | **Deployment is genuinely manual and guarded.** `workflow_dispatch` only; job refuses any ref except `refs/heads/main`; environment branch policy allows `main` only. | `static.yml:10–11,30`; environments API → `main branch` |
| G-8 | **Published artifact is minimal.** Exactly four files; internal docs, agent configs, tests and workflows are **not** served. Verified live: 10 internal paths return 404. | `README.txt`, `AGENTS.md`, `docs/SECURITY_REGISTER.md`, `docs/GOLDEN_AI_HEADQUARTERS.md`, `agents/chief-ai-manager.md`, `.github/workflows/static.yml`, `tests/check_site.py`, `src/golden-core.js` → all **404** |
| G-9 | **No accidental data surface on Pages.** No `.git/config`, no source maps, no `package.json`, no `.env`, no directory listing. | live probes → 404 |
| G-10 | **No cookies set by the site.** Nothing to steal via cookie theft or fixate. | `set-cookie` count on `/` = 0 |
| G-11 | **Transport is sound.** HTTPS enforced (301 from HTTP), HSTS `max-age=31556952`, valid Let's Encrypt certificate (expires 2026-12-29). | `curl -I`, `openssl s_client` |
| G-12 | **No known vulnerabilities in the one third-party library.** GitHub Advisory DB returns 0 advisories for `@supabase/supabase-js`. | `/advisories?ecosystem=npm&affects=@supabase/supabase-js` |
| G-13 | **Account sprawl is minimal.** Exactly 1 collaborator, the founder, with admin. | `/collaborators` |
| G-14 | **Branch deletion and force-push to `main` are blocked** by an active ruleset. | ruleset `28232652` → `deletion`, `non_fast_forward` |

---

## 3. Status changes to the existing register (important)

### SEC-01 — "GitHub Pages publishes the entire repository" → **CLOSED, verified live**

This was the only CRITICAL-class exposure in project history, and it was **still open at the start of this audit**.

- Historical evidence: `/docs/GOLDEN_AI_HEADQUARTERS.md` and `/agents/chief-ai-manager.md` returned **HTTP 200** on 28 Nov 2026.
- During this audit the founder merged PR #4 (`d6acc7e`, 2026-11-29T05:07Z) and dispatched the deploy at **05:11:10Z**.
- Post-deploy verification: all ten internal paths listed in G-8 return **404**. The published artifact is `./site` only.

**Residual risk (POTENTIAL, LOW):** copies fetched while the docs were public may persist in search-engine caches, archives, or the founder's own browser history. The blueprint, registers and agent specifications are business-confidential, not secret. Recommended: request removal from search indexes and confirm no third party archived them.

### SEC-03 — "Supabase RLS unverified" → **reclassified: NOT TESTABLE, because the backend does not exist**

See **SA-01**. RLS cannot be "unverified" and "fine" at the same time; the correct statement is that there is no database to protect and no policy to inspect.

### SEC-06 — "Auth calls have no error handling; failures hang the UI" → **partly incorrect, corrected**

supabase-js returns errors rather than throwing, so the UI does not hang. Verified: `signUp()` against the unreachable backend **resolved** with `{error: {message: "Failed to fetch"}}`. What actually happens is worse in a different way: the user sees a raw technical string (**SA-19**). The "no `try/catch`" observation stands for unexpected exceptions (**SA-20**).

---

## 4. HIGH findings

### SA-01 · The authentication backend does not exist — accounts cannot work, RLS cannot be verified

**Status: VERIFIED** · **Severity: HIGH** · **Reachability today:** auth UI absent, so users are unaffected; the code is inert.

**Evidence**

1. `site/auth.js:4` points at `https://yatmnmezaejsluwqokst.supabase.co`.
2. DNS-over-HTTPS (Cloudflare) for that hostname returns **Status 3 = NXDOMAIN**, with an authoritative SOA. Control: `supabase.com` returns Status 0 with answers. A paused project still resolves; **NXDOMAIN means the project was deleted, or the reference is wrong**.
3. Browser proof: calling `goldenSupabase.auth.signUp({email:'audit-probe@example.invalid', …})` on the real page returns `{"resolved": true, "error": "Failed to fetch", "hasSession": false}`. No account was created; no request could leave the machine.
4. The same dead reference is served by the **live site** (`/golden-digital/auth.js` → same host, same key).

**Impact**

- Any future signup or login fails with a raw network error. The account system is non-functional.
- `docs/HISTORICAL_RECOVERY_REGISTER.md` R-07 records `profiles`, `ai_credits`, `ai_credit_operations` tables and reserve/settle functions. **None of that can be inspected, and the evidence now suggests it no longer exists.** The credit system that the AI workforce depends on has no verified home.
- The publishable key in `site/auth.js:6` belongs to a deleted project. If the founder recreates a project with a **new** reference, the published key is merely stale. If Supabase ever reissues the same reference to a different tenant (unlikely but not impossible), the published key would belong to a project the founder does not control.

**Fix**

1. Confirm in the Supabase dashboard whether the project was deleted or the reference was mistyped.
2. Create a fresh project; record the reference in `docs/` (not in code comments alone).
3. Issue a new publishable key, replace `site/auth.js:6`, and treat the old key as retired.
4. Export the schema (not the data) into `docs/supabase/` so RLS can be reviewed in the repository, as R-07 already recommends.
5. Only then re-open SEC-03 and verify RLS table by table with an anonymous key.

**Effort:** 2–4 hours (plus founder dashboard access).

---

### SA-02 · `main` can be merged with zero approvals and zero required checks

**Status: VERIFIED** · **Severity: HIGH**

**Evidence** — ruleset `28232652` "Protect GOLDEN DIGITAL Main", enforcement `active`:

```
deletion           (blocked)   ✔
non_fast_forward   (blocked)   ✔
pull_request       required_approving_review_count: 0
                   dismiss_stale_reviews_on_push: false
                   require_code_owner_review:   false
                   require_last_push_approval:  false
                   required_review_thread_resolution: true
required_status_checks   ← ABSENT
bypass_actors: []
```

Proof it is not theoretical: **PR #3 and PR #4 both merged with 0 reviews** (`/pulls/3/reviews` → 0, `/pulls/4/reviews` → 0). `ci.yml` runs on pull requests, but nothing forces its result before merge.

**Impact**

`main` is the only branch that can be deployed. A mistaken, malicious or AI-generated change can reach the deployable branch with no human review and no enforced green CI. Combined with **SA-03**, that means one actor can go from "idea" to "live website" with no checkpoint at all.

**Fix**

1. Add rule `required_status_checks` → `Static checks` (the `ci.yml` job name), `strict_required_status_checks_policy: true`.
2. Set `required_approving_review_count: 1`. If the founder is the only human, use the "last push approval" rule and require the second approval from a designated reviewer account (or an explicit founder-approval comment captured as a required check).
3. Add `CODEOWNERS` covering `site/`, `.github/`, `docs/` so ownership is explicit.

**Effort:** 15 minutes in repository settings, plus a policy decision.

---

### SA-03 · The deploy environment has no reviewers — any write-capable identity can publish

**Status: VERIFIED** · **Severity: HIGH**

**Evidence** — `/environments` → `github-pages`:

```
can_admins_bypass: true
protection_rules: [ { type: branch_policy } ]      ← no required_reviewers
deployment_branch_policy: custom → ["main"]
```

**Impact**

The manual gate added in PR #3 stops *accidental* deploys, but not *deliberate* ones. Any account or agent holding a write token can run the workflow and publish whatever is on `main` at that moment. There is no second pair of eyes between `main` and the public internet, and no deployment audit trail beyond the Actions log.

**Fix**

1. Add environment protection rule **Required reviewers** (the founder), so a dispatch waits for an explicit approval.
2. Set `can_admins_bypass: false` once the reviewer flow is trusted.
3. Keep the branch policy at `main` (already correct).

**Effort:** 10 minutes.

---

### SA-04 · The AI workforce runs on the founder's own admin credential; the GACOS boundary is policy, not enforcement

**Status: VERIFIED (configuration) + POTENTIAL (future impact)** · **Severity: HIGH**

**Evidence**

- `docs/SECURITY_REGISTER.md` §7 defines tiers R/D/B/A: a B-tier agent "may not merge, push to `main`, deploy, read secrets".
- `agents/chief-ai-manager.md:218` — "Never expose passwords, API keys, private tokens or customer information."
- Reality: exactly **one** collaborator, the founder, with `admin: true`. Agent sessions authenticate with the founder's `GITHUB_TOKEN`. Nothing in GitHub, CI or the ruleset distinguishes an agent from the founder: SA-02 allows self-merge, SA-03 allows self-deploy.
- This very session holds that token. The only reason nothing was merged or deployed is that the instructions said not to.

**Impact**

Every agent conversation is, technically, a full administrator. A prompt-injected agent, a confused agent, or a compromised session can merge to `main` and publish to the live site, and the audit trail will show the founder's identity. This directly contradicts the blueprint requirement that "the AI workforce must use restricted permissions" (`docs/GOLDEN_AI_HEADQUARTERS.md:392`).

**Fix**

1. Create a dedicated GitHub identity for agents (machine account or GitHub App) with `contents: write` on branches only — no admin, no environment access.
2. Enforce SA-02 and SA-03 so the agent's own permissions cannot complete a merge or deploy.
3. Require founder approval for `workflow_dispatch` via environment reviewers (SA-03).
4. Scope tokens per agent, with expiry; rotate on every role change.
5. Make the commit trail distinguish actors (`Co-authored-by:` is a convention, not a control).

**Effort:** 1 day of setup, then near-zero per session.

---

### SA-05 · Personal data is collected by code with no privacy notice, consent, retention or deletion path

**Status: VERIFIED (code) + POTENTIAL (not live)** · **Severity: HIGH** — register entry SEC-04 confirmed open.

**Evidence**

`site/auth.js:33–48` sends `full_name`, `username`, `phone`, `country`, `preferred_language` into `signUp({ options: { data: … } })`. There is:

- no privacy notice, no terms, no cookie/analytics statement anywhere in `site/`;
- no consent checkbox, no age confirmation;
- no account-deletion or data-export path;
- no retention policy;
- no lawful-basis record for an international user base.

**Impact**

Name + phone + country is directly identifying personal data. Under GDPR (EU/UK), Nigeria's NDPA, and similar regimes, collecting it without notice, consent and a deletion path is unlawful processing — exposing the business to regulator action and fines *before* a single sale. Phone numbers also raise SIM-swap and social-engineering risk for account recovery.

**Fix (before signup is enabled)**

1. Publish Privacy Policy, Terms of Service and an Acceptable Use policy.
2. Add an explicit consent checkbox with a timestamp recorded server-side.
3. Implement "delete my account" that erases the profile row and auth user.
4. Minimise: is `phone` needed at signup, or only at first payout? Defer it.
5. Document retention and the lawful basis in `docs/`.

**Effort:** 1–2 days including legal review of templates.

---

### SA-06 · No account recovery, no MFA, no verified lockout or rate limiting

**Status: VERIFIED (absence) + NOT TESTABLE (Supabase settings)** · **Severity: HIGH**

**Evidence**

- `site/auth.js` implements exactly three operations: `signUp` (line 33), `signInWithPassword` (line 72), `signOut` (line 85). There is **no** `resetPasswordForEmail`, no email-change, no MFA enrolment, no session listing, no "sign out everywhere".
- No lockout, backoff, CAPTCHA or bot protection exists in the client.
- Supabase-side rate limits, email-confirmation enforcement and password policy: **NOT TESTABLE** — the project does not resolve (SA-01).

**Impact**

Users who forget a password are permanently locked out of a system that will hold their business data; the predictable human workaround is shared or reused credentials. No MFA means a single leaked password compromises a merchant account — and with a marketplace planned, that account will eventually hold payouts.

**Fix**

1. Implement password reset (token-based, single-use, short expiry) and email verification before first login.
2. Offer TOTP MFA; require it for any admin or seller-with-payout role.
3. Enforce a minimum password policy client- and server-side.
4. Add CAPTCHA/Turnstile on signup and login when the backend exists.
5. Verify and record Supabase auth settings (rate limits, confirmation, JWT expiry) in `docs/`.

**Effort:** 2–3 days, blocked on SA-01.

---

## 5. MEDIUM findings

### SA-07 · No security headers: no CSP, no clickjacking defence, no MIME sniffing defence

**Status: VERIFIED** · **Severity: MEDIUM**

**Evidence** — `curl -I https://godwinjonathan452-tech.github.io/golden-digital/`:

```
present: strict-transport-security: max-age=31556952
absent : content-security-policy
absent : x-frame-options  (and no frame-ancestors, since no CSP)
absent : x-content-type-options
absent : referrer-policy
absent : permissions-policy
present: access-control-allow-origin: *     ← see SA-17
```

`site/index.html` contains no `<meta http-equiv>` of any kind (grep: 0 matches).

**Impact**

There is no second line of defence behind the (currently clean) rendering code, and no protection against framing. The moment login or payment UI is added, the site becomes framable by any attacker for clickjacking and credential overlay. This is also the mitigation that makes the implicit-flow token exposure (SA-08) materially worse.

**Constraint:** GitHub Pages does not allow custom response headers. Partial mitigation is possible with a `<meta http-equiv="Content-Security-Policy">` tag — but `frame-ancestors` and `report-uri` **do not work in meta tags**.

**Fix**

1. Short term: add a meta CSP (`default-src 'self'; script-src 'self' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: blob:; connect-src 'self' https://<project>.supabase.co; object-src 'none'; base-uri 'self'; form-action 'self'`).
2. Real fix: put Cloudflare (free tier) in front of Pages to set CSP with `frame-ancestors 'none'`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, and to remove the wildcard CORS header.
3. Add a check to `tests/check_site.py` that the CSP meta exists and that no inline event handlers (`onclick=`) are introduced.

**Effort:** 2 hours for meta CSP; half a day for Cloudflare.

---

### SA-08 · Supabase client uses the implicit flow: tokens arrive in the URL fragment and live in `localStorage`

**Status: VERIFIED** · **Severity: MEDIUM**

**Evidence**

- `site/auth.js:10–13` calls `createClient(URL, KEY)` with no options.
- Inside the pinned bundle: `flowType: 'implicit'` and `detectSessionInUrl: !0` are the defaults.

**Impact**

With implicit flow, confirmation and recovery links return `#access_token=…&refresh_token=…` in the fragment. Those tokens land in browser history, in any screenshot or screen-share, and in the address bar of a shared device. The session then persists in `localStorage`, readable by any script that ever achieves execution — which matters because there is no CSP (SA-07).

**Fix**

`createClient(URL, KEY, { auth: { flowType: 'pkce', detectSessionInUrl: true } })`, and keep the redirect allow-list in Supabase narrow.

**Effort:** 30 minutes (plus testing the email link round-trip).

---

### SA-09 · Deploy job uses tag-pinned third-party actions while holding `pages: write` and `id-token: write`

**Status: VERIFIED** · **Severity: MEDIUM**

**Evidence** — `.github/workflows/static.yml:37,39,41,49`: `actions/checkout@v4`, `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3`, `actions/deploy-pages@v5`; `ci.yml:21,24` similarly. Tags are mutable; a compromised or repointed tag executes with the deploy job's permissions and can publish arbitrary content or mint an OIDC token.

**Fix:** pin to full commit SHAs with a comment naming the version; enable Dependabot for `github-actions` so pins are updated deliberately (see SA-10).

**Effort:** 30 minutes.

---

### SA-10 · Dependabot alerts are disabled and nothing watches dependencies

**Status: VERIFIED** · **Severity: MEDIUM**

**Evidence**

- `/dependabot/alerts` → `"Dependabot alerts are disabled for this repository."`
- No `.github/dependabot.yml`, no `package.json`, no lockfile.
- `ci.yml:29` runs `python3 -m pip install --quiet pyyaml` — **unpinned**, resolved fresh on every run.

**Impact**

The only runtime dependency is pinned with SRI (good), but nothing will tell the founder when a CVE lands in it, and the CI dependency is a moving target that could break or be compromised without a record.

**Fix:** enable Dependabot alerts + security updates; add `dependabot.yml` for `github-actions` and `pip`; pin `pyyaml==<version>`.

**Effort:** 20 minutes.

---

### SA-11 · No monitoring, alerting or incident detection

**Status: VERIFIED (absence)** · **Severity: MEDIUM** — register entry SEC-09 confirmed open.

**Evidence:** no Sentry, no uptime probe, no log aggregation, no alerting. GitHub Pages gives an access log nobody reads. A defacement, a broken deploy or an auth outage would be discovered by a customer.

**Fix:** free-tier Sentry (browser errors), free uptime monitor (5-minute probe of the live URL), and a documented incident channel. Add a deploy-success check that fetches the live URL after publishing.

**Effort:** 2 hours.

---

### SA-12 · Upload handling has no size limit; MIME check is client-side only; blob URL is never revoked

**Status: VERIFIED** · **Severity: MEDIUM** (self-inflicted / local only)

**Evidence** — `site/index.html:220,279–300`:

```js
if (!file.type.startsWith("image/")) { … }        // client-side, spoofable
imageURL = URL.createObjectURL(file);             // never revoked
const target = scaleToFit(this.width, this.height, MAX_PHOTO_EDGE);  // caps pixels AFTER decode
```

There is no `file.size` check. A 200 MB or 30000×30000 image is fully decoded by the browser before being scaled, which crashes or freezes mid-range phones — the exact devices this product targets.

**Impact:** availability only; no server upload exists, so nothing is stored or executed remotely. When uploads move server-side, this becomes an abuse vector.

**Fix:** reject `file.size > 10 * 1024 * 1024` with a clear message; check `image.width * image.height` after `createImageBitmap` with `resizeWidth` (decodes at target size); `URL.revokeObjectURL(imageURL)` after load; keep the MIME check as UX, not security.

**Effort:** 1 hour.

---

### SA-13 · No vulnerability disclosure policy, no CODEOWNERS, public repo with no licence

**Status: VERIFIED** · **Severity: MEDIUM**

**Evidence:** `git ls-tree -r origin/main` contains no `SECURITY.md`, no `.github/CODEOWNERS`, no `LICENSE`; repository `license: null`, `allow_forking: true`, `has_wiki: true`.

**Impact:** a researcher who finds a flaw has no private channel and may disclose publicly; there is no ownership rule to trigger review; without a licence the code's legal status for a commercial platform is ambiguous, and forks can be presented as the original.

**Fix:** add `SECURITY.md` (contact + 90-day disclosure), `CODEOWNERS` for `site/`, `.github/`, `docs/`, and a licence decision recorded in `docs/DECISIONS.md`.

**Effort:** 1 hour.

---

### SA-14 · No backup or audit-trail mechanism, although the blueprint requires both

**Status: VERIFIED (absence)** · **Severity: MEDIUM**

**Evidence:** `docs/GOLDEN_AI_HEADQUARTERS.md:411` — "The system must maintain backups and an audit trail for important operations." No backup workflow, no export schedule, no audit log store exists. Git covers the website; nothing covers the future database.

**Impact:** with no data yet, impact is zero — but the marketplace and credit system cannot launch on a platform that has never proven it can restore.

**Fix:** document a restore runbook now; add a scheduled `pg_dump`/Supabase backup check before the first real user; log privileged actions (deploys, role changes, payouts) to an append-only store.

**Effort:** 1 day, before marketplace.

---

### SA-15 · Google Fonts loaded from a third party with no integrity check

**Status: VERIFIED** · **Severity: MEDIUM** (privacy) / LOW (integrity)

**Evidence:** `site/styles.css` `@import` from `fonts.googleapis.com`; two font files from `fonts.gstatic.com`. CSS cannot carry SRI, so a compromise of that host can inject arbitrary CSS (and therefore exfiltrate form values via attribute selectors). It also sends every visitor's IP to Google — a GDPR issue for EU visitors and a legal risk the founder inherits.

**Fix:** self-host the two woff2 files in `site/` (adds ~60 KB, removes two origins, removes the render-blocking import, removes the third-party IP disclosure). This also simplifies the CSP in SA-07.

**Effort:** 1 hour.

---

### SA-16 · Auth client is published before its UI, with no rate limiting or bot protection configured

**Status: POTENTIAL** · **Severity: MEDIUM**

**Evidence:** `site/auth.js` loads on every page and instantiates a client against the project (no network call at load — verified). No form exists, so no handler fires. Supabase rate limits/CAPTCHA: **NOT TESTABLE** (SA-01).

**Impact:** today, none. Once a signup form is added, the endpoint is immediately public and unattended: bot signups, credit abuse (the blueprint's `ai_credits` model), and email-bombing through the confirmation flow.

**Fix:** configure Supabase auth rate limits and CAPTCHA before enabling the form; add server-side checks (Edge Function) for anything that costs money; keep the publishable key but treat every client call as untrusted.

**Effort:** part of SA-01 remediation.

---

## 6. LOW findings

| ID | Finding | Status | Evidence | Fix |
|---|---|---|---|---|
| SA-17 | `access-control-allow-origin: *` on every Pages response | VERIFIED | response headers | Front with Cloudflare and drop the wildcard |
| SA-18 | Auth events and the user's **email** are logged to the console | VERIFIED | `site/auth.js:97,100` | remove or gate behind a debug flag |
| SA-19 | Raw backend errors shown to users (`"Failed to fetch"`) | VERIFIED | browser test of `signUp` | map errors to friendly text; never echo internals |
| SA-20 | CDN outage throws an uncaught `ReferenceError` and kills all auth code | VERIFIED | `Network.setBlockedURLs` → `ReferenceError: supabase is not defined at auth.js:8`; rest of page still worked | guard with `typeof supabase !== 'undefined'` and show a retry notice |
| SA-21 | No `favicon.ico` binary (inline SVG only) | VERIFIED | `/favicon.ico` → 404 | acceptable; add a 32×32 ICO only if old clients matter |
| SA-22 | Stale legacy Pages field `source: {branch: main, path: /}` remains alongside `build_type: workflow` | VERIFIED | `/pages` API | harmless today; if anyone switches back to legacy builds, the whole repo is republished (SEC-01 returns) |
| SA-23 | No custom 404 page | VERIFIED | `custom_404: false`, `/404.html` → 404 | add `site/404.html` |
| SA-24 | CI does not run on pushes to `main` (`branches-ignore`) | VERIFIED | `ci.yml:6–10` | either run it on `main` or rely on required status checks (SA-02) |
| SA-25 | Wiki enabled, forking allowed, issue templates with no security template | VERIFIED | repo API, `.github/ISSUE_TEMPLATE/` | disable wiki; keep forking if open-source is intended |
| SA-26 | Account enumeration possible through Supabase auth error messages | POTENTIAL | `site/auth.js:63–66` echoes `error.message` | return a neutral message for signup/login failures |

---

## 7. OWASP Top 10 (2021) assessment

| Risk | Verdict | Where |
|---|---|---|
| **A01 Broken Access Control** | **HIGH** | SA-02 (0 approvals), SA-03 (no deploy reviewers), SA-04 (agent = admin). No server-side authorization exists to test — nothing to bypass yet. |
| **A02 Cryptographic Failures** | **MEDIUM** | TLS/HSTS good (G-11); implicit-flow tokens in URL fragment and `localStorage` (SA-08); no secrets in history (G-3, G-4). |
| **A03 Injection** | **PASS** | No `eval`/`document.write`; all interpolations escaped (G-1); no workflow injection (G-6); no SQL layer exists. |
| **A04 Insecure Design** | **HIGH** | SA-01 (no backend), SA-05 (no privacy/consent/deletion), SA-06 (no recovery/MFA), SA-16 (no rate limits), SA-14 (no backup/audit). |
| **A05 Security Misconfiguration** | **MEDIUM** | SA-07 (headers), SA-10 (Dependabot off), SA-09 (mutable action tags), SA-22 (stale Pages source). |
| **A06 Vulnerable & Outdated Components** | **MEDIUM** | Only one runtime dependency, pinned + SRI verified (G-2), 0 advisories (G-12); no monitoring (SA-10). |
| **A07 Identification & Auth Failures** | **HIGH** | SA-06 (no MFA/recovery/lockout), SA-08 (implicit flow), SA-26 (enumeration). |
| **A08 Software & Data Integrity Failures** | **MEDIUM** | SRI verified genuine (G-2); actions tag-pinned (SA-09); no SBOM or signed releases. |
| **A09 Logging & Monitoring Failures** | **MEDIUM** | SA-11 — nothing monitors the site or the workflows. |
| **A10 SSRF** | **N/A today** | No server-side fetch exists. Becomes relevant when Edge Functions call AI providers — enforce an allow-list then. |

**OWASP API Security Top 10 (2023), for the Supabase-as-API model that will exist:**

| Risk | Position |
|---|---|
| API1 BOLA / IDOR | **NOT TESTABLE** — no tables resolve. When rebuilt: every table needs RLS with `auth.uid()` predicates, and `profiles` must never be readable by `anon`. |
| API2 Broken Authentication | SA-06, SA-08 |
| API3 Broken Object Property Level Authorisation | `user_metadata` currently stores `phone`, `country`, `full_name`; user metadata is user-writable in Supabase. Never authorise on `user_metadata` — use `app_metadata` or a server-controlled table. |
| API4 Unrestricted Resource Consumption | SA-16 (no rate limits configured/verifiable) |
| API5 BFLA | No roles exist yet; plan `app_metadata.role` + RLS, never client-side role checks |
| API8 Misconfiguration | SA-07, SA-10 |
| API9 Inventory Management | No API inventory; Supabase auto-generated REST exposes every table in `public` unless RLS denies |

---

## 8. Payments, marketplace, AI usage and administrator security

Nothing in these areas exists yet, so these are **design constraints**, not defects. Getting them wrong later is how platforms lose money and licences.

**Payments (not implemented — verified: 0 matches for any provider)**

- Keep card data entirely out of scope: hosted checkout only (Stripe Checkout / Paystack / Flutterwave). Never render a card field in `site/`.
- Verify payment webhooks **server-side** with signature checks; never trust a client "payment succeeded" flag.
- Idempotency keys on every charge and payout; reconcile daily.
- Marketplace funds flow needs a ledger with double-entry records and an audit trail (SA-14).
- PCI DSS: with hosted checkout and no card data stored, scope is minimal (SAQ A). Do not drift from that.

**Marketplace (not implemented)**

- Sellers must never be able to read another seller's orders: RLS on `orders` with `seller_id = auth.uid()`.
- Trust and safety (blueprint GOLDEN SHIELD) needs a real report/abuse pipeline before listings open.
- Fraud controls: velocity limits, payout holds for new sellers, KYC before payout.

**AI usage (not implemented — verified: no keys, no provider)**

- No AI key may ever reach the browser (register principle 1; D-103). All model calls belong in Edge Functions with server-side keys.
- The credit system must be server-authoritative: reserve → settle, keyed on the verified session, never on a client-supplied user id (register principle 2).
- Prompt injection becomes a live threat the moment agents read user content: treat model output as untrusted input, never let a model trigger a privileged action without a server-side authorisation check.
- Cost controls: per-user quotas, hard spend caps, and an alert at 50/80/100 % of budget. Without this, one loop can burn the month's budget overnight.

**Administrator security**

- There is no admin interface — good, nothing to attack. The admin is the founder's GitHub account (admin on the repo) and the Supabase dashboard.
- **NOT TESTABLE:** whether that account has 2FA enabled. Given it can merge and deploy a public site and will hold customer data, 2FA is mandatory, with recovery codes stored offline.
- Add a second "break-glass" admin only when there is a team; never share credentials between people and agents (SA-04).

---

## 9. Not tested — stated plainly

| Area | Why | Risk of assuming it is fine |
|---|---|---|
| Supabase RLS, policies, functions, auth settings, rate limits | Project hostname is NXDOMAIN (SA-01) | Total. This is the single biggest unknown in the project. |
| GitHub secret scanning / push protection status | `security_and_analysis: null`; API returns 403 for this token | Medium — code scanning may be silently off |
| Repository Actions secrets list | 403 (needs admin) | Low — no workflow references secrets |
| Deploy keys, webhooks | `/keys` 403; `/hooks` returned `[]` (empty) | Low |
| Founder account 2FA and session security | No account-level API access | High for a platform holding money |
| Whether internal docs were archived/indexed while public (SEC-01) | Cannot query third-party caches exhaustively | Low — confidential, not secret |
| Mobile device-level risks (shared devices, screen capture of tokens) | Out of scope for a browser audit | Medium for implicit flow (SA-08) |
| Live bot/fraud behaviour | No endpoints exist | N/A today |

---

## 10. Prioritised remediation roadmap

**P0 — before any account feature is enabled (blocking)**

1. **SA-01** Restore or replace the Supabase project; rotate the published key; export schema to `docs/supabase/`.
2. **SA-05** Privacy policy, terms, consent, deletion path.
3. **SA-06** Password reset, email verification, MFA for privileged roles, password policy.
4. **SA-08** Switch to PKCE.
5. **SA-16** Rate limits + CAPTCHA before the first form goes live.

**P1 — before the first deploy of anything new (this week)**

6. **SA-02** Required status checks + 1 approval on `main`; add `CODEOWNERS`.
7. **SA-03** Required reviewer on the `github-pages` environment.
8. **SA-04** Separate agent identity with branch-only rights; retire founder-token agent sessions.
9. **SA-07** Meta CSP now; Cloudflare proxy for real headers.
10. **SA-10** Dependabot alerts + `dependabot.yml`; pin `pyyaml`.
11. **SA-09** Pin actions to SHAs.
12. **SA-11** Sentry + uptime monitor + post-deploy smoke check.
13. **SA-13** `SECURITY.md`, licence decision.

**P2 — before marketplace or payments**

14. **SA-14** Backup/restore runbook and privileged-action audit log.
15. RLS design review table by table; `app_metadata` for roles; never authorise on `user_metadata`.
16. Payment integration only via hosted checkout, with server-side webhook verification.
17. **SA-12** Harden uploads before they leave the browser.

**P3 — hardening and polish**

18. **SA-15** Self-host fonts (removes a third-party origin and the GDPR issue).
19. **SA-17 / SA-18 / SA-19 / SA-20 / SA-23 / SA-26** — the LOW cluster; cheap, one afternoon together.
20. **SA-22** Record the decision that Pages must never return to legacy builds.
21. **SA-24** Decide CI-on-main policy.
22. **SA-25** Disable the wiki.

---

## 11. What this audit did and did not do

**Did:** read the whole repository at `d6acc7e`; scanned all 32 commits at blob level for credentials; recomputed the SRI hash; queried GitHub settings, rulesets, environments, collaborators, advisories; inspected live response headers and TLS; probed ten internal paths for exposure; ran the real site in headless Chromium to test the CDN-outage path and the auth error path against the unreachable backend; confirmed DNS state via authoritative DoH.

**Did not:** modify, delete or rename any file (this report is the only new file); merge, deploy, push or dispatch anything; reconfigure any GitHub setting; print, copy or transmit any credential (the publishable key appears here masked as `sb_publishable_…`); attempt to read another party's data; run destructive or load tests; claim any fix that was not demonstrated.

**Verification is repeatable.** Every finding lists its evidence so the founder can re-run it: `curl -I` for headers, the ruleset API for SA-02, `/environments` for SA-03, DoH for SA-01, `Network.setBlockedURLs` for SA-20, and `tests/check_site.py` for the static invariants.

---

**Awaiting founder approval.** No remediation has been started. On approval, the recommended first action is P0 items 1 and 5 together, because a restored backend without rate limits and privacy controls would move SA-01 from "inert" to "live and unattended" — which is worse than the current state.
