# GOLDEN DIGITAL — Historical Recovery Register

Purpose: record approved requirements that are **known to exist but are not
fully recoverable** from the repository or the saved blueprints. Per v5.0 §13,
missing detail is never invented — it is listed here until it can be recovered
from the founder's original conversations.

Each entry records: what is missing, what evidence exists, why it matters, and
how to recover it.

---

## 1. Unrecovered items

### R-01 · The 95-module inventory (18 Nov 2026)

| | |
|---|---|
| Evidence | v5.0 §13 confirms a "95-module GOLDEN WORLD INTELLIGENCE NETWORK concept was discussed on 18 Nov 2026" and that the saved summary "does not provide a fully verifiable 95-item inventory" |
| Impact | The module register in v5.0 §4 lists roughly 40 modules. It cannot be claimed as the full 95. Any roadmap that assumes completeness is wrong |
| Recovery | Search the original conversation archive; export the module list verbatim; append here with date |

### R-02 · Earlier GOLDEN DIGITAL / Godwin AI / Goldy AI assistant direction

| | |
|---|---|
| Evidence | v5.0 §13 lists: personal AI assistant, web first then Android/iOS, memory, search, translation, vision, files, agents, tasks, device controls, languages including Hausa/Yoruba/Igbo/Pidgin/Swahili, a multi-stage pipeline, a "Golden Proof" loop, and a creator route |
| Impact | These are approved historical context that must be reconciled with the current unified scope, not discarded. Some may imply modules missing from v5.0 §4 |
| Recovery | Locate the original design discussions; reconstruct the multi-stage pipeline and Golden Proof loop definitions |

### R-03 · GOLDEN SHIELD requirements document

| | |
|---|---|
| Evidence | `GOLDEN_MASTER_BLUEPRINT.md` §11 states "requirements established" for GOLDEN SHIELD, but no requirements document exists in the repository |
| Impact | An entire security module's requirements are referenced but not written down |
| Recovery | Founder recollection, or re-derive from v5.0 §7 |

### R-04 · GOLDEN AI STUDIO exploration

| | |
|---|---|
| Evidence | v4.0 §11: "partially explored; capabilities require verification" |
| Impact | No artefact records what was explored, so nothing can be verified or built upon |
| Recovery | Founder recollection |

### R-05 · Creative Director design conversation (9 Nov 2026)

| | |
|---|---|
| Evidence | `GOLDEN_CHANGELOG.md` records the date and that it was "upgraded"; only a one-line summary survives |
| Impact | The actual creative decisions (ad concepts, presenter choice, music direction, narration style, storyboard structure) are lost |
| Recovery | Founder recollection; the current implementation is rule-based and may not match the original intent |

### R-06 · GOLDEN CORE architecture discussion

| | |
|---|---|
| Evidence | Changelog: "unified platform architecture discussed" at commit `b691a09` |
| Impact | `golden-core.js` exists as an orphan implementation with no record of the architecture it was meant to serve |
| Recovery | Founder recollection |
| Status 29 Nov 2026 | **File preserved, not deleted.** Audited: it defines `window.GOLDEN_CORE` (a keyword classifier plus status metadata), no page loads it, and it is approved content named in the blueprint (commit `b691a09`), GD-029 and `README.txt`. It moved from `site/golden-core.js` to `src/golden-core.js` so the published site carries only code that runs. The architecture behind it is still unrecovered. |

### R-07 · Supabase backend state

| | |
|---|---|
| Evidence | v5.0 §9 records `profiles`, `ai_credits`, `ai_credit_operations` tables and reserve/settle functions with service-role restrictions, and that `auth.users` was empty at the 18 Nov 2026 check |
| Impact | **No SQL, migration, Edge Function or schema file exists in the repository** — verified 0 occurrences of `ai_credits` and `ai_credit_operations` in all tracked files. The backend may or may not exist |
| Recovery | Inspect the Supabase dashboard: table list, RLS policies, function definitions; export the schema (not the data) to `docs/supabase/` |

### R-08 · Decision authorship

| | |
|---|---|
| Evidence | No record existed of who approved what, or when, before this session |
| Impact | Governance claims were unverifiable |
| Recovery | Partially addressed by `DECISIONS.md`; historical decisions before 27 Nov 2026 remain unattributed |

### R-09 · Privacy, retention and age policy

| | |
|---|---|
| Evidence | No privacy notice, terms, age policy or retention schedule exists anywhere |
| Impact | Registration collects name, phone, email and country without a stated lawful basis |
| Recovery | Founder + legal; required before signup is enabled |

### R-10 · Brand assets, domain and support contact

| | |
|---|---|
| Evidence | No logo files, no chosen domain, no support email in the repository |
| Impact | Needed for launch, SEO and legal pages |
| Recovery | Founder |

### R-11 · Language coverage decision

| | |
|---|---|
| Evidence | v5.0 §13 names five languages historically; no definitive list |
| Impact | Scope and cost of GOLDEN TRANSLATE are unbounded |
| Recovery | Founder decision — tracked as D-005 |

### R-12 · "Other creative production capabilities"

| | |
|---|---|
| Evidence | v5.0 §4 refers to "other creative production capabilities discussed for the platform" without enumerating them |
| Impact | Unknown scope |
| Recovery | Founder recollection |

### R-13 · Test evidence before 27 Nov 2026

| | |
|---|---|
| Evidence | No test register, no CI history beyond deployment, no recorded verification of any feature |
| Impact | v5.0 §9's claim that the Video Studio prototype "has been tested … exporting an animated branded video" cannot be re-verified from the repository |
| Recovery | Re-test and record in `TEST_REGISTER.md` when a real photo and a desktop browser are available |

---

## 2. Recovery process

1. When a requirement is recovered, add it to this file with date, source and
   the founder's confirmation.
2. Add the corresponding item to `PROJECT_MASTER_REGISTER.md` with the next free
   ID and status **ANI**.
3. If the recovery contradicts an existing entry, record the conflict in
   `DECISIONS.md` — do not silently overwrite.
4. Never infer a missing decision to fill a gap.

---

## 3. Known contradictions and tensions

| # | Tension | Where | Resolution needed |
|---|---|---|---|
| C-1 | Five free AI uses vs. professional video ads: a free video could cost more than a month of hosting | v5.0 §6 vs §5 | D-001 |
| C-2 | Phone verification is required, but SMS is a paid service with no free option | v5.0 §6 | Budget approval |
| C-3 | v5.0 puts Video Studio (Phase 1) before credits/auth (Phase 2), so cost metering arrives after the costly feature | v5.0 §11 | Accepted with mitigation: free pipeline first |
| C-4 | v4.0 defined 50 roles in 10 departments; v5.0 defines a different 50-seat roster | 4§4 vs 5§3 | v5.0 governs as the newer approved document; v4.0 roster retained as history. Founder to confirm |
| C-5 | v4.0 lists Supabase as a "candidate" tool; the repository already depends on it | 4§10 vs `site/auth.js` | Documentation lag — Supabase is in use |
| C-6 | v5.0 §9 says the video prototype "has been tested"; no test evidence exists in the repo | 5§9 | Re-test (R-13) |
| C-7 | Low-bandwidth/low-end Android target vs. heavy client-side canvas video recording | 5§8 vs §5 | Server-side rendering (Phase 1 task 1-2) |
