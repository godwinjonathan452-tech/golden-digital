# GOLDEN DIGITAL — Roadmap

**Authority:** Phase definitions come from Master Blueprint v5.0 §11 and are
founder-approved. Everything below the phase headings is execution detail,
which may be revised by the founder at any time.

**Current position:** Pre-Phase 0. No product phase has started.

---

## 1. Where the project actually stands

| Phase | Approved scope | Actual state |
|---|---|---|
| Pre-phase | Deployment and publishing safety | **3 of 4 items done, 1 BLOCKED** (see §2) |
| Phase 0 | Research and validation | Not started |
| Phase 1 | First exceptional product — Video Studio | Prototype only |
| Phase 2 | Secure platform foundation | Not started |
| Phase 3 | Business workspace | Not started |
| Phase 4 | Global communication and commerce | Not started |
| Phase 5 | Education and skills | Not started |
| Phase 6 | Specialist domains | Not started |
| Phase 7 | Enterprise and public sector | Not started |
| Parallel | GACOS and 50-agent workforce | Architecture written, 0 agents active |

---

## 2. Pre-phase — deployment and publishing safety

This work precedes Phase 0 because the current deployment configuration
publishes the entire repository, including internal documentation and, if
committed, the v5.0 blueprint itself.

| # | Task | Status | Evidence |
|---|---|---|---|
| P-1 | Move public assets into `site/` | **DONE** — commit `9f4a4eb` | `git mv`, history preserved |
| P-2 | Point the Pages artifact at `./site` | **DONE** — `static.yml` | `tests/check_site.py: workflow_publishes_site_only` |
| P-3 | Add `.gitignore` for secrets, dependencies, build output | **DONE** — commit `9f4a4eb` | 57 lines |
| P-4 | Switch GitHub Pages source to "GitHub Actions" | **DONE 28 Nov 2026** — founder action | Pages API reports `build_type: workflow`, `status: built`; live site HTTP 200 |

**P-4 is done.** Pages now builds from the workflow, so the `site/` merge is
safe and `./site` becomes the published root on the first deploy after merge.

**Publishing is manual (D-006).** The deploy workflow has no push trigger, so a
merge changes nothing public. Release happens only from Actions → "Deploy
static content to Pages" → Run workflow → `main`, by the founder.

**Remaining exposure until merge:** `main`'s `static.yml` still uploads
`path: '.'` and still runs on push. A push to `main` before the merge would publish the whole
repository; `/docs/GOLDEN_AI_HEADQUARTERS.md` and `/agents/chief-ai-manager.md`
already answer HTTP 200. The merge replaces that workflow. Until then: no push
to `main`, and no deploy without founder approval.

---

## 3. Phase 0 — Research and validation (not started)

Approved outputs: competitor landscape, user needs, unmet needs, interviews,
a measurable first customer problem, and differentiation.

| # | Task | Depends on | Cost |
|---|---|---|---|
| 0-1 | Define the first customer group and their problem | founder input | $0 |
| 0-2 | Competitor teardown (Canva, CapCut, Meta ad tools, local Nigerian equivalents) | — | $0 |
| 0-3 | Interview 5–10 target users | founder access | $0 |
| 0-4 | Define measurable success for the first product | 0-1 | $0 |
| 0-5 | Confirm the definition of "one AI use" (blocks Phase 2 design) | founder decision | $0 |

---

## 4. Phase 1 — First exceptional product: Video Studio

Approved progression (v5.0 §11): audio-capable prototype → real TTS narration
and music → generated scenes and presenters → server-side rendering →
variants and quality checks.

| # | Task | Status | Notes |
|---|---|---|---|
| 1-1 | Current canvas prototype | **DONE (prototype)** | Silent 8s WebM; text layout fixed 27 Nov 2026 |
| 1-2 | Minimum server-side key proxy | Not started | Prerequisite for any paid AI provider |
| 1-3 | Real narration (TTS) | Not started | Free path: Piper (offline, $0) |
| 1-4 | Captions/subtitles | Not started | Free path: Whisper ($0) |
| 1-5 | Background music | Not started | Free path: MusicGen, or licensed-free library |
| 1-6 | Scene assembly with real motion | Not started | Free path: FFmpeg/Remotion + licensed-free stock video |
| 1-7 | MP4/H.264 output (iOS-compatible) | Not started | FFmpeg transcode |
| 1-8 | Multiple variants | Not started | Depends on 1-6 |
| 1-9 | Generative scenes and AI presenters | Not started | **Paid**: ~$0.05–0.50+/second — needs founder approval |
| 1-10 | Platform-ready formats (9:16, 1:1, 16:9) | Not started | Cheap once 1-6 exists |

**Recommendation:** deliver 1-2 … 1-8 on the free pipeline first. It satisfies
"moving video with voice and music" at $0 in generation fees, and defers the
only genuinely expensive dependency.

---

## 5. Phase 2 — Secure platform foundation

| # | Task | Depends on | Blocked by |
|---|---|---|---|
| 2-1 | Signup/login/logout UI wired to Supabase | — | — |
| 2-2 | RLS policies verified on every table | Supabase dashboard access | — |
| 2-3 | Email verification and password reset | mail provider (free tier) | — |
| 2-4 | Phone verification | SMS provider | **Paid** — founder approval |
| 2-5 | Server-side credit ledger (reserve → settle → refund, idempotent) | 2-1, "one AI use" definition | GD-105 OPEN |
| 2-6 | Server-side identity for every write (never trust client user ID) | 2-1 | — |
| 2-7 | Privacy policy, terms, deletion path | legal review | **Paid** (optional) |
| 2-8 | Error monitoring (Sentry free tier) | — | — |

---

## 6. Phases 3–7 — not started

| Phase | First dependency |
|---|---|
| 3 — Business workspace | Auth + storage (Phase 2) |
| 4 — Global commerce | Payment provider, legal entity, tax advice |
| 5 — Education | Partner schools, safeguarding policy |
| 6 — Specialist domains | Domain experts, legal compliance per sector |
| 7 — Enterprise/public sector | Security review, audit, procurement |

Anything in Phases 3–7 that touches money, health, education, emergency
response or government requires founder approval **and** partner/legal
involvement before code is written.

---

## 7. Parallel track — GACOS and the workforce

| Stage | Deliverable | Status |
|---|---|---|
| G0 | Registers, `AGENTS.md`, decision log, issue template, CI | **DONE 27 Nov 2026** (this session) |
| G1 | 12 first stations with a working task registry | Not started |
| G2 | Engineering stations (backend, DB, AI routing, security) | Not started |
| G3 | Operations stations (monitoring, marketing, trust & safety) | Not started |
| G4 | Expansion to remaining seats | Not started |

No agent is active. See `agents/GACOS.md` §5 for the activation gate that must
be satisfied before any agent may be described as operational.

---

## 8. Sequencing risks accepted knowingly

1. **Video before security (v5.0 order).** Phase 1 precedes the credit system
   that would meter AI spend. Mitigation: the free pipeline costs nothing, and
   task 1-2 (server-side proxy) must land before any paid provider is enabled.
2. **Phone verification is a paid dependency** that Phase 2 assumes.
3. **Deployment is safe to merge but not yet merged** (P-4 done). `main` still
   carries the root-publishing workflow, so nothing should be pushed to `main`
   until `agent/overnight-hardening` merges.
