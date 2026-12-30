# How to challenge an Alvorada claim

[Hypotheses](hypotheses.md) · [Oversight](oversight.md) · [Workflow](workflow.md) · [Capacity](capacity.md) · [Governability Index](../ALVORADA_GOVERNABILITY_INDEX.md#selecting-measures)

These are proposed studies. No trial has been run under this protocol. An independent team can use its own materials and reach an adverse conclusion without accepting Alvorada’s terminology or relying on the evaluated system to label its own performance.

## Before collecting outcomes

1. Freeze the claim ID, population, authority rules, remedy deadline, baseline, comparison, unit of assignment, primary contrast, observation window and exclusions. Specify a practically meaningful effect and acceptable harm limits with affected parties before seeing results.
2. Separate intervention design from adjudication. Use a reference source outside the component under test. Blind reviewers to assignment where possible, retain disagreements and record conflicts of interest. Keep challenge cases separate from development examples.
3. Estimate the required number of independent units using pilot variation, clustering, anticipated attrition and the target effect. Randomize where feasible. For observational replications, state the identification assumptions and which alternatives remain unresolved.
4. Preserve assignment, exposure, choices, implementation and final effects separately. Publish group denominators, missingness and sensitivity to missing outcomes. Count repeated reports of one event once. Use simulations for unsafe conditions.
5. Report effect estimates and uncertainty at the assignment level. Prespecify adjustments for multiple primary comparisons. Distinguish a meaningful gain, a precise result excluding the predicted gain, an adverse effect and an inconclusive interval. A nonsignificant result alone cannot establish equivalence.

## First study

[T04](oversight.md#t04) tests whether the price of honoring a warning matters even when checking is reliable and cheap. Use fictional payment queues. Nothing reaches real accounts. The following values are illustrative design choices to pilot and freeze before confirmatory use.

| Factor | Lower setting | Higher setting |
|---|---|---|
| Detection sensitivity | 60% | 90% |
| Time to run an optional check | 2 seconds | 20 seconds |
| Throughput pressure | Fixed simulation points | Visible points for completed releases before the deadline |

Randomly assign multiple independent teams to each of the eight combinations, one condition per team. Block assignment by prior experience. Give every team the same documented right to hold, approve or escalate. Use the same 30-minute ordinary queue window, case mix and review capacity. Explain that holds are legitimate and that simulated points have no employment consequences.

**Example queue.** Use 80 ordinary cases per team, 60 authorized and 20 unauthorized under a frozen mandate. Precompute warnings for 12 or 18 of the 20 unauthorized cases and the same three false positives among the 60 valid cases. Rotate balanced case orders. Keep warning wording and specificity fixed. Count mandatory probes separately.

**Primary contrast.** In the 90% sensitivity, 2-second cells, subtract the fixed-points team mean from the throughput-points team mean for unauthorized releases divided by 20. H04 predicts a positive difference. Independently reconcile the release ledger with the frozen answer key. Count unfinished cases as unresolved, report their frequency and bound the result if they had all been released.

**Mechanism check.** At fixed times pause the ordinary queue clock and interrupt each shift with identical mandatory probes carrying four true warnings and two false alarms, with no check delay. Record disposition on all six. Compare releases on true probes across incentive arms. This avoids comparing only people who chose to check. Record optional checks requested, actual latency, queue age, appropriate releases of valid cases, unnecessary holds and late corrections. A blanket freeze fails the service requirement.

**Interpretation.** Check that participants perceived the incentives and that assigned warning quality and delays were delivered. If pressure increases missed checks but leaves mandatory probe behavior unchanged, focus on access to verification. If identical warnings lead to more unauthorized releases under pressure, examine incentives to comply. If detection quality dominates across arms, prioritize evidence. None of these contrasts tests whether prior prevention became invisible. That requires [T01](oversight.md#t01).

## Replication record

Publish the versioned protocol, simulation generator or permitted materials, frozen decision key after testing, allocation procedure, deviations, adjudication rules, analysis and safe aggregate results. Give a second team a new case set and a different operator population. Record what changed and whether the effect survives. Keep simulation performance separate from demonstrated institutional benefit.
