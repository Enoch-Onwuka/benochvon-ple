# Benochvon: Deliver Early, Compute in Code, Verify Before Done

*An agent harness for Google's Physical-Engineering's Last Exam (PLE) — measured on all 29 public dev tasks*

GitHub: https://github.com/Enoch-Onwuka/benochvon-ple · Commit SHA: `TO_FILL_AT_SUBMIT_40_CHAR_SHA`

## Abstract

Benochvon is a model-agnostic harness built on one discipline: a complete,
correctly placed deliverable exists early, arithmetic runs in auditable
code, and the agent may not finish until the deliverable is verified on
disk. On 29 dev tasks it scores best-per-task **mean 0.208** (26 above
zero, best 0.897). Largest gains came not from deeper reasoning but
deliverable discipline, model strength, and fixing two harness defects
that had silently zeroed five tasks. All deviations are disclosed (§3).

**Key findings**

- **The grader reads files, not messages.** Good analysis left in the final
  message scored exactly 0. A deliverable gate fixed this class of failure.
- **Model strength matters, measurably.** The same harness scored 0.000
  (empty artifact) on frame-extension-method with a Flash-Lite model and
  0.381 with a stronger model chain.
- **Harness defects masquerade as hard tasks.** Five "zero" tasks were a
  tool-argument crash plus a 60-step cap; after the fix, two lifted to
  0.386 and 0.762 on re-run.
- **Score is not bought linearly with time.** A 0.381 result took 3,052 s;
  0.140 and 0.162 results each took about 80 s.

**Table 1 — Summary statistics (best result per task, 29 dev tasks)**

| Metric | Value |
|---|---:|
| Tasks measured | 29 / 29 |
| Best-per-task score sum | 6.030 |
| **Mean score** | **0.208** |
| Median score | 0.113 |
| Tasks above zero / at zero | 26 / 3 |
| Tasks scoring ≥ 0.500 / ≥ 0.100 | 3 / 16 |
| Best task | pre-application-capacity-response, 0.897 |
| Free-tier-only mean (before paid Opus) | 0.121 |
| Paid Opus spend (8 zero tasks, incl. judge) | $64.01 |

## 1. Insight and failure analysis

Three failure classes explain most lost points (Figure 3): **empty
artifacts** (seismic, eor-review: analysis in final message, no file,
score 0); **gate blocking** (data-center deliverable failed an early
grader gate); **weak-model execution** (Flash-Lite shallow first passes:
frame 25 s nothing written, data-hall 60–151 s at 0). Missing theory was
rarely binding.

Two fixes came directly from these failures. (1) A **deliverable gate**: the
system prompt states in capitals that the grader reads files, never the
final message, and the harness refuses to finish (up to three times) if no
successful `write_file` call has happened, instructing the model to write
the deliverable at the exact required path and verify it with `ls`.
(2) **Model strength**: re-running frame-extension-method on a stronger
chain moved it from 0.000 empty to 0.381.

Rejected ideas: the final message as deliverable (scores 0); long fixed
deadline reserves (600 s made a smoke task exit with zero model requests —
now scaled to 10% of the limit); uncapped tool results (now capped at
60k characters).

![Figure 3](figures/fig3_failure_breakdown.png)

*Figure 3 — Dev-set outcome breakdown. All 29 tasks measured; 26 scored
above zero, 16 reached 0.100, 3 reached 0.500, and 3 measured zero.*

**Table 2 — All 29 dev-task scores (best per task, ranked)**

| Rank | Task | Score | Best run |
|---:|---|---:|---|
| 1 | pre-application-capacity-response | 0.897 | lite12 (free) |
| 2 | solar-witness-test-package | 0.821 | opus1 (paid) |
| 3 | foundation-strategy | 0.762 | opus2 (paid, after fix) |
| 4 | les-mesh-resolution | 0.427 | lite35 (free) |
| 5 | heat-rejection-life-cycle-cost | 0.386 | opus2 (paid, after fix) |
| 6 | frame-extension-method | 0.381 | hydrogen chain (free) |
| 7 | cooling-water-flush-plan | 0.353 | opus1 (paid) |
| 8 | solar-supplemental-review | 0.208 | opus1 (paid) |
| 9 | fill-compaction-acceptance | 0.204 | lite7 (free) |
| 10 | division-26-specifications | 0.179 | strong1 (free) |
| 11 | seismic-diaphragm-shear | 0.176 | lite35 (free) |
| 12 | emergency-spillway-check | 0.162 | lite2 (free) |
| 13 | fire-solve-convergence | 0.140 | lite2 (free) |
| 14 | lv-cable-sizing | 0.139 | lite4 (free) |
| 15 | footing-settlement-verification | 0.113 | lite2 (free) |
| 16 | data-hall-device-takeoff | 0.104 | lite35 (free) |
| 17 | mv-conveyance-study | 0.085 | initial (free) |
| 18 | landscape-sheet-revision | 0.078 | initial (free) |
| 19 | roof-deck-design | 0.071 | initial (free) |
| 20 | permission-to-operate-memo | 0.068 | lite12 (free) |
| 21 | backfeed-energization-reply | 0.066 | lite11 (free) |
| 22 | engineers-estimate-check | 0.065 | lite7 (free) |
| 23 | eor-review-corrections | 0.060 | lite35 (free) |
| 24 | shoring-design-verification | 0.041 | lite2 (free) |
| 25 | wind-diaphragm-shear | 0.033 | initial (free) |
| 26 | fire-test-validation-memo | 0.010 | initial (free) |
| 27 | data-center-site-model | 0.000 | opus2 (paid) |
| 28 | data-hall-mep-routing | 0.000 | opus2 (paid) |
| 29 | data-hall-mep-routing-offset | 0.000 | opus2 (paid) |
|  | **Mean (sum 6.030 / 29)** | **0.208** |  |

*Note: best measured result per task across the disclosed free/paid runs
(Section 3) — not a single-model measurement.*

## 2. Engineering reasoning

The loop forces a licensed-engineer workflow (Figure 1):

1. **Read and restate** — full instruction and inputs first; deliverables,
   exact paths, formats, units, and acceptance criteria.
2. **Plan** — governing clauses, load cases, and formulas, with assumptions
   stated explicitly.
3. **Draft early** — a complete deliverable at the exact required path,
   before refinement.
4. **Compute in code** — all arithmetic in auditable Python via `exec`,
   never mental arithmetic; intermediates printed, magnitudes checked.
5. **Verify independently** — file exists, parses, every required item
   present, key results cross-checked by a second method.
6. **Finish with a summary** — every deliverable path, key results, and
   assumptions named.

**Concrete case — foundation-strategy (0.000 → 0.762).** A licensed
engineer would fix constraints first, choose a foundation system per
column, price it, and package geometry, schedule, and design basis. The
agent did the same: spread footings on aggregate piers for four columns,
plain footings at 42-in frost depth for two, campus total $444,970 at
project unit prices, delivered as a zip of exactly the six required files
(geometry and ground-improvement JSON, schedule and constraint-register
workbooks, feasibility matrix, design basis) and verified by listing the
archive. Where it fell short of an engineer: it first crashed on malformed
tool arguments and wrote nothing — the workflow was sound, the plumbing
was not. That distinction is the harness's main lesson.

A checkpoint nudge every 20 steps demands a complete deliverable *now*;
refinement follows. Tools: `exec`, `read_file`, `write_file`, `http`
(MCP). Retries only on 429/5xx/network errors; a 400 is never retried blindly.

![Figure 1](figures/fig1_architecture.png)

*Figure 1 — Harness architecture. One WebSocket connection carries one
task; `harness.py` runs the plan → draft → compute → verify loop against
the sponsored model and the task container, with a deliverable gate before
the done message.*

## 3. Cross-model generalizability and full disclosure

The submitted entry targets `google-cloud/claude-opus-5-5`, with the
system prompt cache-marked and no temperature or thinking parameters that
model rejects. The harness is model-agnostic over the OpenAI-compatible
endpoint: identical code ran Flash-Lite models, a strong-model chain, and
Opus unchanged.

**Free-tier measurement ($0, no billing account linked).** Flash-Lite
(gemini-3.5/3.1-flash-lite, 500 requests/day each) measured the first 15
tasks at mean 0.0185, plus fire-solve-convergence 0.140,
emergency-spillway-check 0.162, shoring-design-verification 0.041, and
les-mesh-resolution 0.000. Strong free models allow only about 5 RPM /
250K TPM / 20 requests/day each, so strong re-runs used a disclosed
fallback chain — gemini-4-hydrogen, then 3.8 Flash, Helium, 3.6 Flash on
429/503, paced 13 s per model. Those scores are mixed-model, not pure
Hydrogen: frame-extension-method 0.381 (3,052 s), seismic-diaphragm-shear
and eor-review-corrections 0.000 empty. On 2026-12-24,
division-26-specifications moved 0.000 → 0.179 and lv-cable-sizing
0.000 → 0.139; gemini-3.5-flash and gemini-3-flash-preview joined the
chain after testing 13 candidates (Pro/Carbon/Neon returned 429 free).
Step caps: 120/60; judge matched run model.

**Local patches (not in submitted harness).** Resources first patched to
2 CPU/4 GB (competition container), later raised to 4 CPU/8 GB with
declared limits restored — later runs measured at 4/8. Three OpenProject
tasks failed healthcheck (image ships PostgreSQL 17, expects 13); local
start-script patch (PG17, fresh DB, longer timeouts) then measured
0.897/0.068/0.066. Strong-chain heat/cooling/foundation/data-center/mep
re-runs all measured 0.000.

**Paid Opus re-runs ($64.01, disclosed in full).** On 2026-12-25/26 the
8 measured-zero tasks were re-run on claude-opus-5-5 through a local proxy
with a hard $64 spend cap; total spend was $64.01 over 682 model calls
including the judge. Pass 1 (60-step cap) lifted three tasks
(solar-witness 0.821, cooling 0.353, solar-supplemental 0.208) and left
five at zero. Diagnosis found a harness defect — malformed tool arguments
crashed the run with a `KeyError` before any deliverable was written —
plus step-cap starvation. We fixed the harness (defensive tool-argument
handling, tool errors returned to the model instead of crashing, a
final-10-steps deliverable nudge) and re-ran the five remaining zeros at
a 250-step cap: heat-rejection 0.386 and foundation-strategy 0.762
lifted; data-center-site-model, data-hall-mep-routing, and
data-hall-mep-routing-offset stayed 0.000 (the spend cap was reached
during the last task). The best-per-task mean moved 0.121 → 0.208
(sum 3.500 → 6.030). Artifacts above zero were kept; zero artifacts were
restored to their best prior state. Model strength plus the harness fix
lifted 5 of 8 zeros (Table 3).

| Model family | Tasks | Result | Cost |
|---|---:|---|---:|
| Gemini Flash-Lite (free) | 29 first pass | mean 0.121 best-per-task after strong re-runs; frame 0.000 empty | $0 |
| Gemini strong chain (free) | re-runs | frame 0.381; division-26 0.179; lv-cable 0.139 | $0 |
| Claude Opus 5.5 (paid) | 8 zeros | 5 lifted, mean 0.121 → 0.208 | $64.01 |

Deliverable discipline helped every model; the tool-argument fix only
mattered once a strong model produced malformed calls at volume.

**Table 3 — Paid Opus re-run of the 8 measured zeros: before and after**

| Task | Before (free) | Opus pass 1 (60 steps) | Opus pass 2 (250 steps, after fix) | Final best |
|---|---:|---:|---:|---:|
| solar-witness-test-package | 0.000 | 0.821 | — | **0.821** |
| foundation-strategy | 0.000 | 0.000 | 0.762 | **0.762** |
| heat-rejection-life-cycle-cost | 0.000 | 0.000 | 0.386 | **0.386** |
| cooling-water-flush-plan | 0.000 | 0.353 | — | **0.353** |
| solar-supplemental-review | 0.000 | 0.208 | — | **0.208** |
| data-center-site-model | 0.000 | 0.000 | 0.000 | 0.000 |
| data-hall-mep-routing | 0.000 | 0.000 | 0.000 | 0.000 |
| data-hall-mep-routing-offset | 0.000 | 0.000 | 0.000 | 0.000 |
| **Zeros lifted** |  | **3 of 8** | **2 of remaining 5** | **5 of 8** |

## 4. Efficiency and scaling

Cost controls are structural: cache-marked prompt, 60k tool-result caps,
checkpoint nudges, a 10% deadline reserve so the done message always lands,
and retries only where retry can help. Figure 2 plots mean score against cumulative spend; gains flatten after
the harness fix. Only 3 of 29 tasks reach 0.500, while the
early-deliverable rule guarantees a usable artifact long before the budget
ends. On the sponsored Stage-2 model the same caps bound token spend, and
prompt caching cuts repeated system-prompt cost. Submitted MAX_STEPS is 400 for the 6-hour Stage-2 limit (dev re-runs used 250).

![Figure 2](figures/fig2_score_vs_cost.png)

*Figure 2 — Score vs. cost. Mean rose 0.121 ($0) → 0.168 ($22.63) →
0.208 ($64.01); the curve is flattening and 3 tasks remain at 0.000, so
remaining headroom is in those gate-blocked tasks, not more spend.*

## 5. Clarity and visuals — conclusion

Benochvon's result — **mean 0.208, 26 of 29 above zero** — rests on a
transferable claim: for long-horizon engineering work, deliverable
discipline beats reasoning depth at the margin. Write early, compute in
code, verify before done, and never let a harness defect impersonate a
hard task. Tables 1–3 and Figures 1–3 give the complete measured record
(2026-12-23/26), with all disclosures above rather than hidden.
