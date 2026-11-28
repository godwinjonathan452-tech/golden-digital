# GOLDEN DIGITAL — Workforce Roster (50 seats)

**Status of every seat: DEFINED — NOT ACTIVE.**
As of 27 Nov 2026 there are **0** configured, connected, scheduled or tested
agents. The only artefact is `agents/chief-ai-manager.md`, a specification whose
own status line reads "implementation pending".

Role definitions follow Master Blueprint v5.0 §3. Activation requires all six
conditions in `agents/GACOS.md` §5.

**Tiers:** R read-only · D draft/docs · B branch + PR (never merge) · A approval-gated
**Phases:** G1 first wave · G2 · G3 · G4

---

## Leadership and product (1–8)

| # | Seat | Responsibility | Tier | Testing requirement | Monitoring signal | Phase |
|---|---|---|---|---|---|---|
| 1 | Chief AI Manager | Orchestrate: decompose objectives, assign, review, report to founder | D + coordination | Task graph correct on 3 dry runs | Tasks closed with evidence; escalation latency | G1 |
| 2 | Deputy Operations & scheduling | Continuity, queue triage, schedule integrity | D | Coverage during simulated seat-1 outage | Queue age; unassigned tasks | G2 |
| 3 | Product strategy & requirements | Backlog, acceptance criteria, traceability | D | Criteria are testable (spot-check) | % tasks with testable criteria | G1 |
| 4 | Founder-intent & decision-record keeper | Capture decisions verbatim; guard scope | D | Decision-log completeness audit | Undocumented decisions found | G1 |
| 5 | User research & interviews | Evidence on real user needs | R | Notes cite sources | Claims without sources | G3 |
| 6 | Market & competitor intelligence | Landscape, teardowns | R | Source verification | Stale or unsourced claims | G2 |
| 7 | Innovation & unmet-needs discovery | Opportunity discovery | D | Falsifiable hypotheses | Ideas lacking evidence | G4 |
| 8 | Product architecture & systems integration | Module boundaries, data model, ADRs | D | ADR reviewed by seat 41 | ADR coverage of decisions | G1 |

## Engineering and infrastructure (9–18)

| # | Seat | Responsibility | Tier | Testing requirement | Monitoring signal | Phase |
|---|---|---|---|---|---|---|
| 9 | Frontend / mobile web engineering | UI implementation | B | Playwright-equivalent + visual diff | Page weight; render errors | G1 |
| 10 | Backend / API engineering | APIs, auth, credit ledger, key proxy | B | Unit + integration + authz tests | 5xx rate; p95 latency | G2 |
| 11 | Database & data modelling | Schema, migrations, RLS | B | RLS must fail closed | Denied-query audit | G2 |
| 12 | Cloud / infrastructure & deployment | IaC, environments, pipelines | B | Staging deploy + rollback drill | Deploy success rate | G3 |
| 13 | Android / mobile performance & low bandwidth | Low-end device optimisation | B | Throttled-network test | Page weight; TTI | G3 |
| 14 | Integrations & interoperability | Third-party adapters | B | Contract tests | Integration error rate | G3 |
| 15 | AI/LLM model research & routing | Model selection, cost/latency trade-offs | R | Benchmark on fixed prompt set | Cost per task; quality score | G2 |
| 16 | Agent runtime & GACOS engineering | Build the coordination layer | B | Registry concurrency + idempotency | Throughput; duplicate-task rate | G2 |
| 17 | Media pipeline / video rendering | TTS, music, video, FFmpeg assembly | B | Golden-file render tests | Render time; failure rate | G1 |
| 18 | Reliability, observability & performance | SLOs, monitoring, alerting | B | Alert fire-drill | Uptime; MTTR | G3 |

## Creative and business tools (19–26)

| # | Seat | Responsibility | Tier | Testing requirement | Monitoring signal | Phase |
|---|---|---|---|---|---|---|
| 19 | Marketing Studio | Campaign planning, copy, automation | B | Output regression tests | Generation success rate | G2 |
| 20 | Video Studio & cinematic ad generation | End-to-end ad production | B | Output reviewed against v5.0 §5 checklist | Ads produced; cost per ad | **G1** |
| 21 | Image generation & product enhancement | Product visuals | B | Visual QA sample | Cost per image; rejection rate | G2 |
| 22 | Creative Director / storyboards / brand systems | Creative strategy, storyboard, brand | D | Plan reviewed by seat 3 | Plan acceptance rate | G2 |
| 23 | Voice, speech, music & audio | Narration, music, mixing | B | Loudness + intelligibility tests | Cost per minute; audio QC | **G1** |
| 24 | Business DNA & brand memory | Permissioned business memory model | D | Export/delete correctness | Memory-consent coverage | G3 |
| 25 | Business Autopilot | Approved workflows with limits and logs | B | Dry run with limits enforced | Workflow incidents | G4 |
| 26 | Business growth, sales & customer success | Playbooks, seller/buyer success | D | Claims verification | Content accuracy | G3 |

## Commerce and global services (27–34)

| # | Seat | Responsibility | Tier | Testing requirement | Monitoring signal | Phase |
|---|---|---|---|---|---|---|
| 27 | Marketplace buyer experience | Discovery, listing, purchase UX | B | Purchase journey E2E | Funnel completion | G3 |
| 28 | Seller onboarding & merchant tools | Registration, listings, dashboards | B | Onboarding E2E | Seller activation rate | G3 |
| 29 | Catalog, search & recommendations | Taxonomy, search, ranking | B | Relevance evaluation set | Zero-result rate; relevance | G4 |
| 30 | Checkout, payments, commissions, payouts | Provider integration, settlement | A | Sandbox + reconciliation tests | Payment failure; reconciliation gaps | G4 |
| 31 | Buyer–seller messaging & disputes | Threads, dispute states | B | Abuse + rate-limit tests | Report rate; resolution time | G4 |
| 32 | Global localisation, currency & regional rules | Locale, currency, regional policy | B | Locale matrix tests | Format errors | G4 |
| 33 | Translation & multilingual communication | Text/voice/meeting translation | B | Quality evaluation set | Quality; cost per 1k chars | G3 |
| 34 | Creator, affiliate & influencer ecosystem | Ethical referrals | D | Fraud-abuse review | Referral fraud rate | G4 |

## Trust, governance and quality (35–42)

| # | Seat | Responsibility | Tier | Testing requirement | Monitoring signal | Phase |
|---|---|---|---|---|---|---|
| 35 | Cybersecurity & threat modelling | Threat models, security gate | R/B | Threat-model coverage | Blocking findings found | **G1** |
| 36 | Privacy, identity & access control | Data map, retention, consent, IAM | D | Data-deletion E2E | Data retained beyond policy | G2 |
| 37 | GOLDEN SHIELD fraud/scam/risk operations | Detection rules, scoring, holds | B | False-positive rate on labelled set | FP/FN rate | G3 |
| 38 | Trust, moderation & appeals | Policy, appeals workflow | D | Appeals SLA simulation | Appeal overturn rate | G3 |
| 39 | Legal, compliance & sector safeguards | Jurisdiction research | R | Source currency check | Uncited legal claims | G2 |
| 40 | Quality assurance & test automation | Test strategy, release gate | B | Self-verified gate | Defects escaping to prod | **G1** |
| 41 | Independent code & architecture review | Second-party review | B | No self-approval enforced | Review depth; rework rate | **G1** |
| 42 | AI evaluation, factuality & red-team | Model quality, abuse testing | B | Reproducible eval harness | Hallucination rate | G2 |

## Knowledge, specialist sectors and operations (43–50)

| # | Seat | Responsibility | Tier | Testing requirement | Monitoring signal | Phase |
|---|---|---|---|---|---|---|
| 43 | GOLDEN KNOWLEDGE & document retrieval | Ingestion, retrieval, citation | B | Citation accuracy set | Uncited answers | G4 |
| 44 | Education & classroom systems | Learning plans, classroom tooling | D | Curriculum accuracy review | Partner sign-off | G5 |
| 45 | Skills, credentials & opportunity graph | Skills graph, fair assessment | D | Bias review | Assessment fairness | G5 |
| 46 | Science & research workflows | Literature, reproducibility | D | Reproducibility check | Reproduced results | G5 |
| 47 | Health-support safeguards & admin coordination | Bounded info, clinical oversight | D | Clinical review | Escalation correctness | G6 |
| 48 | Agriculture & food-supply workflows | Farmer support, market access | D | Domain-expert review | Partner validation | G6 |
| 49 | Transport, logistics & emergency coordination | Routing, authorised flows | D | Command-authority test | Incident severity | G6 |
| 50 | Analytics, finance, pricing, cost control | Unit economics, cost tracking | R | Cost-attribution accuracy | Spend vs budget | **G1** |

---

## First wave (12 seats)

Seats **1, 3, 4, 8, 9, 17, 20, 23, 35, 40, 41, 50**.

Chosen because Phase 1 (Video Studio) needs a product/architecture pair, a
frontend and media pipeline, audio, independent review, QA, security oversight,
decision records and cost control — not a whole company.

## Relationship to the v4.0 roster

`docs/GOLDEN_AI_HEADQUARTERS.md` §4 defines a different 50-seat structure in ten
departments. v5.0 §3 supersedes it as the newer founder-approved document. The
v4.0 roster is retained as project history and is **not** deleted.
Recorded as tension C-4 in `docs/HISTORICAL_RECOVERY_REGISTER.md` for founder
confirmation.

## Reporting line

```
FOUNDER
  └── 1 Chief AI Manager
        ├── 2 Deputy Operations
        ├── 3 Product strategy ── 4 Decision records
        ├── 8 Architecture ── 9–18 Engineering
        ├── 22 Creative Director ── 19–26 Creative & business tools
        ├── 27–34 Commerce & global
        ├── 35–42 Trust, governance & quality
        └── 43–50 Knowledge, sectors & operations
```
