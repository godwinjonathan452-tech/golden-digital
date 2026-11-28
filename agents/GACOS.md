# GACOS — GOLDEN AI Coordinated Operating System

**Status:** architecture specification. **No part of GACOS is running.**
**Created:** 27 Nov 2026 · **Authority:** Master Blueprint v5.0 §2, §3, §11

GACOS is the coordination layer that lets 50 specialist seats behave as one
team. It is infrastructure, not a product feature, and it is not implemented.

---

## 1. What GACOS must guarantee

| Guarantee | Mechanism |
|---|---|
| One shared source of truth | Task registry in GitHub Issues + Project board |
| Every action attributable | Git commits, PRs, issue history |
| No work claimed without proof | Evidence-gated completion |
| No scope drift | Register + decision log + review gates |
| No unauthorised consequences | Permission tiers + founder approval gate |
| No runaway cost | Per-task budget with hard stop |
| Handoff without loss | Explicit handoff records on the task |
| Recoverable state | Everything in git; no agent-local memory is authoritative |

Source: v5.0 §2 — "Agents must share approved project context, task status,
evidence, decisions, interfaces and handoffs through a common source of truth.
They must not behave as 50 disconnected chatbots."

---

## 2. Components

### 2.1 Task registry

Storage: GitHub Issues, one issue per task, plus a Project board view.

| Field | Required | Notes |
|---|---|---|
| Task ID | yes | `GD-<module>-<seq>`, e.g. `GD-VIDEO-012` |
| Title | yes | imperative, ≤ 80 chars |
| Description | yes | intent, constraints, explicit out-of-scope |
| Owner | yes | one seat number; no shared ownership |
| Priority | yes | P0 critical · P1 high · P2 normal · P3 low |
| Status | yes | see state machine |
| Dependencies | if any | blocking task IDs |
| Expected result | yes | observable outcome |
| Verification method | yes | the test that proves it |
| Evidence | on completion | commit, PR, test output, screenshot |
| Cost budget | yes | max model/provider spend; 0 if none |
| Permission tier | yes | R / D / B / A |
| Phase | yes | 0–7 or G0–G5 |
| Founder approval | if required | decision reference in `DECISIONS.md` |

### 2.2 State machine

```
BACKLOG → PLANNED → READY → IN_PROGRESS → REVIEW → COMPLETED
                             │            │
                             ├→ BLOCKED   └→ AWAITING_FOUNDER_APPROVAL → COMPLETED
```

Rules:
- `COMPLETED` requires an evidence artefact. No exceptions.
- `AWAITING_FOUNDER_APPROVAL` can only be exited by a recorded founder decision.
- `BLOCKED` requires a written reason and the specific unblocking action.
- A task may return from REVIEW to IN_PROGRESS without limit; it may not skip REVIEW.

### 2.3 Project memory

| Layer | File | Who writes |
|---|---|---|
| Always loaded | `AGENTS.md` | maintainers, with founder approval for rule changes |
| Approved scope | `docs/PROJECT_MASTER_REGISTER.md` | append-only, with source references |
| Decisions | `docs/DECISIONS.md` | founder for decisions; agents may add recommendations |
| Security | `docs/SECURITY_REGISTER.md` | security review |
| Verification | `docs/TEST_REGISTER.md` | whoever ran the test |
| History | `GOLDEN_CHANGELOG.md` | every meaningful change |
| Blueprint | v5.0 documents, `GOLDEN_MASTER_BLUEPRINT.md` | **read-only to agents** |

Agents read `AGENTS.md` and the relevant register **before** proposing work.

### 2.4 Review gates

| Gate | Owner | Passes when | Blocks |
|---|---|---|---|
| G-1 Spec review | seat 3 (product requirements) + seat 8 (architecture) | criteria are testable and in scope | task leaving READY |
| G-2 Independent review | seat 41 — never the author | diff matches criteria; no secrets; no feature removal; no scope creep | task leaving REVIEW |
| G-3 QA verification | seat 40 | tests exist, run, and pass; evidence attached | COMPLETED |
| G-4 Founder approval | founder only | recorded in `DECISIONS.md` | merge, deploy, spend |

Self-approval is prohibited. If only one seat is available, the task waits.

---

## 3. Communication protocol

1. **No peer-to-peer chat.** Coordination happens by writing to tasks. This is
   the single most important rule — it is what prevents 50 disconnected agents.
2. **Every claim carries evidence.** A status without an artefact is opinion.
3. **One-hop escalation.** Any seat escalates to seat 1; only seat 1 addresses
   the founder. The founder is never flooded by 50 agents.
4. **Cross-domain findings are filed, not remembered.** Security → tag
   `security` → seats 35 and 1. Cost anomaly → tag `cost` → seat 50.
   User complaint → tag `product` → seat 3.
5. **No silent scope change.** If the task is wrong, set `BLOCKED` and explain.
6. **Disagreement is recorded.** Both positions go on the task; seat 1 decides;
   the founder decides anything above that.
7. **Handoffs are explicit.** The receiving seat records inputs, assumptions
   and acceptance criteria before starting.

---

## 4. Permission model

| Tier | Read | Write docs | Code/PR | Merge/deploy | Spend | Secrets |
|---|---|---|---|---|---|---|
| R — read-only | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| D — draft | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| B — branch | ✅ | ✅ | ✅ (own branch + PR) | ❌ | ❌ | ❌ |
| A — approval-gated | ✅ | ✅ | ✅ | only with recorded approval | only with approval | never |

Non-negotiable for every tier:
- no service-role key, no payment key, no customer data export
- `main` is protected; CI must pass
- commits identify the acting seat
- no agent may modify `AGENTS.md` rules or the blueprint

---

## 5. Activation gate — when a seat becomes "active"

A seat may be described as **active** only when all six are true:

1. Role specification written and reviewed (G-1)
2. Credentials scoped to its tier and revocable
3. One dry-run task completed successfully
4. Output reviewed by a second seat (G-2)
5. Evidence recorded in the registry and `TEST_REGISTER.md`
6. Founder sign-off recorded

Until then its status is **defined — not active**.
As of 27 Nov 2026: **0 of 50 seats are active.**

---

## 6. Cost control

1. Cheap model for triage, formatting and documentation; strong model for
   architecture, review and security.
2. Every task carries a cost budget; exceeding it stops the task and escalates.
3. No always-on polling. Scheduled jobs only where a schedule is justified.
4. Weekly cost report (seat 50): spend by task, by seat, by provider.
5. Free tiers are exhausted before paid tiers are considered.
6. Any new paid dependency requires G-4 approval first.

---

## 7. Observability

| Signal | Why |
|---|---|
| Tasks completed with evidence / total | Real throughput, not activity |
| Review rework rate | Quality of the first attempt |
| Defects escaped to production | Whether QA works |
| Cost per completed task | Whether the workforce is affordable |
| Escalations per week | Whether decomposition is failing |
| Blocked duration | Where the process stalls |
| Duplicate task rate | Whether coordination is working |

v5.0 §12 is explicit: measure the workforce by accepted tasks, review quality,
defect reduction, integration success, cost, latency and founder satisfaction —
**not by agent count.**

---

## 8. Implementation stages

| Stage | Content | Exit criteria | Cost |
|---|---|---|---|
| G0 | Registers, `AGENTS.md`, decision log, issue template, tests | Registers exist; tests pass | $0 — **DONE 27 Nov 2026** |
| G1 | 12 first stations + live registry | One task travels BACKLOG→COMPLETED with evidence | $0 |
| G2 | Engineering stations + server proxy | Auth and credits tested; keys server-side | $0–25/mo |
| G3 | Operations stations | Weekly ops report from real data | $0–25/mo |
| G4 | Remaining seats, on demand | Each seat passes the activation gate | usage-based |

G1 recommended first stations: 1, 3, 4, 8, 9, 17, 20, 23, 35, 40, 41, 50 —
chosen because Phase 1 is the video pipeline, not a whole company.

---

## 9. What GACOS is not

- It is not 50 chat windows.
- It is not a claim that agents are working now.
- It is not a substitute for product value. v5.0 §11: "The workforce is a means
  to build the product, not a substitute for delivering product value."
