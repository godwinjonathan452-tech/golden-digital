# GOLDEN DIGITAL — Security Register

**Owner:** Godwin Jonathan · **Maintainer:** security review on every change
**Created:** 27 Nov 2026 · **Status:** living document

Blueprint basis: v5.0 §7 (Shield, privacy, security, human governance) and
v5.0 §10 (technical rules). This register records risks, controls and evidence.
It never records secrets.

---

## 1. Security principles (non-negotiable)

1. Secrets live server-side only. No service-role key, paid AI key, card detail
   or private key may appear in browser code, prompts, logs or git.
2. Identity is derived from a verified session on the server. A user-supplied
   user ID must never be trusted for credit deductions or data access.
3. Least privilege for people, services and agents.
4. Deny by default; allow explicitly.
5. Every consequential action is attributable: who, what, when, which commit.
6. Uncertain automated signals are never treated as proof (no auto-permanent-ban).
7. Collect the minimum data and explain why.

---

## 2. Risk register

| ID | Risk | Severity | Evidence | Status |
|---|---|---|---|---|
| SEC-01 | **GitHub Pages publishes the entire repository** (internal docs, agent configs, and the v5.0 blueprint if committed) | **High** | Pages now `build_type: workflow`, but `main`'s workflow still uploads `path: '.'`. Probe 28 Nov 2026: `/docs/GOLDEN_AI_HEADQUARTERS.md` and `/agents/chief-ai-manager.md` return **HTTP 200** | **OPEN — fix is written and tested on `agent/overnight-hardening`; closes on merge** |
| SEC-02 | **Merging the `site/` move would break the live site** | **High** | Was: Pages built from root. Now `build_type: workflow`; the branch's `static.yml` uploads `./site`, which contains `index.html` | **CLEARED 28 Nov 2026** — the merge now deploys `./site` correctly; guarded by `workflow_publishes_site_only` and `site_publishes_no_internal_files` |
| SEC-03 | Supabase RLS unverified while a public client key is in use | **High** | `site/auth.js:4–6`; no schema or policy files in the repo | **OPEN — needs dashboard verification** |
| SEC-04 | No privacy notice, terms or deletion path while collecting name/phone/country | **High** | `site/auth.js` signup payload | **OPEN — required before signup is enabled** |
| SEC-05 | No Content-Security-Policy | Medium | no `Content-Security-Policy` meta or header | **OPEN** — the CDN pinning half of this entry is fixed, see SEC-14 |
| SEC-06 | Auth calls have no error handling; failures hang the UI | Medium | `site/auth.js` handlers | **OPEN** |
| SEC-07 | Phone verification requires a paid SMS provider | Medium | v5.0 §6 requirement | **BLOCKED — budget approval** |
| SEC-08 | Client-side video export excludes iOS (WebM + `captureStream`) | Medium | `site/index.html` recorder | **OPEN** |
| SEC-09 | No monitoring or alerting; incidents would be invisible | Medium | no Sentry/uptime configured | **OPEN** |
| SEC-10 | No `.gitignore` on `main`; risk of committing `.env` in future | Low | `.gitignore` exists only on the branch | **MITIGATED ON BRANCH** |
| SEC-11 | Canvas advertisement text overflow | Low | fixed 27 Nov 2026 | **CLOSED — `tests/check_canvas_text.js`** |
| SEC-12 | Header button class typo rendered a stray control on desktop | Low | fixed 27 Nov 2026 | **CLOSED — `tests/check_site.py`** |
| SEC-13 | No automated secret scanning in CI | Medium | no CI beyond deploy | **OPEN** |
| SEC-15 | A merge published the live site with no review step | Low | Pages `build_type: workflow` plus a `push` trigger meant merge = release | **FIXED 29 Nov 2026** — deploy runs only on `workflow_dispatch` and the job is guarded by `github.ref == 'refs/heads/main'`; `deploy_triggers_manual_only` and `deploy_requires_main_ref` fail if either guard is removed. Effective on `main` after the branch merges |
| SEC-14 | No dependency pinning/SRI for the Supabase CDN script | Medium | `site/index.html` | **FIXED 28 Nov 2026** — pinned to `2.119.2` with `integrity="sha384-…"` and `crossorigin="anonymous"`; verified in a browser that the pinned bundle loads and exposes `createClient`; `check_site.py :: cdn_scripts_pinned` fails any future unpinned external script |

---

## 3. Current secrets posture (verified 27 Nov 2026)

| Check | Result |
|---|---|
| `service_role` anywhere in history | **None found** |
| `sb_secret` / private keys / `sk-…` / AWS keys in history | **None found** |
| `.env` or certificate files ever committed | **None** |
| Credentials present in code | Supabase project URL + publishable key only — public by design |
| Paid AI provider keys | **None issued, none stored** |

The publishable key is safe to expose **only if** RLS is correctly configured.
That is unverified (SEC-03), which is why it is still a High risk.

---

## 4. Data protection requirements for the next build

Before any user data is stored in production:

1. Enable and test RLS on every table; test that one user cannot read another's rows.
2. Encrypt in transit (HTTPS enforced) and at rest (provider default + backups).
3. Derive the user ID from the JWT server-side; never accept it from the client.
4. Record consent and provide export + deletion.
5. Log security-relevant events (signup, login failure, password reset, credit
   change) without logging secrets or full personal data.
6. Define retention periods and document them.

---

## 5. Fraud, trust and safety requirements (GOLDEN SHIELD)

| Capability | Status |
|---|---|
| Buyer/seller reporting | Not built |
| Fake listing detection | Not built |
| Fake review detection | Not built |
| Suspicious transaction monitoring | Not built |
| Human review queue for ambiguous cases | Not built |
| Notices, reasons and appeals | Not built |
| Proportionate enforcement (holds before bans) | Policy written, not enforced |

Implementation rule: automation may raise risk signals; a human decides
consequences for ambiguous cases; every enforcement action carries a reason
and a route to appeal.

---

## 6. Founder approval required (before action)

Any of these must be recorded in `docs/DECISIONS.md` before execution:

- production deployment, merging to `main`
- destructive database operations or migrations
- deleting important files or history
- changes to authentication or security policy
- spending money, activating a paid service, starting a subscription
- financial transactions and payment provider configuration
- contracts and legal commitments
- permanent user suspension or account deletion
- disclosing customer data to a third party
- changes to the business model or pricing
- changing what the platform publicly claims

---

## 7. Agent security boundary (GACOS)

| Tier | May | May not |
|---|---|---|
| R — read-only | read repo/docs/logs, analyse, report | write, push, call paid APIs |
| D — draft | write drafts, docs, specs | touch code, push, deploy |
| B — branch | create `agent/*` branch, commit, open PR, run tests | merge, push to `main`, deploy, read secrets |
| A — approval-gated | perform one specific approved action | act on standing authority |

Additional rules: no agent receives a service-role or payment key; credentials
are scoped per agent and revocable; every agent action leaves a git or issue
trail; commit authorship identifies the acting agent.

---

## 8. Incident response (minimum viable)

1. Contain: revoke the credential or disable the feature.
2. Assess: what data, which users, how long.
3. Notify: founder immediately; affected users and regulators if required by law.
4. Fix, then add a regression test and a register entry.
5. Record the incident in `GOLDEN_CHANGELOG.md` without secrets or personal data.
