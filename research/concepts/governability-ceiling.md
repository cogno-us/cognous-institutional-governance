# Governability Ceiling

The Governability Ceiling is the maximum level of activity an institution can sustain while maintaining its ability to understand, supervise, direct and correct that activity within acceptable limits.

The limit is conditional on complexity, autonomy, timing, interdependence, reversibility and the seriousness of the consequences. A system may continue processing above the ceiling. A backlog is a reason to investigate. Establish which obligation failed under what conditions.

| Concept | Central question |
| --- | --- |
| Governability Ceiling | How much activity can we currently govern? |
| Governability Gradient | Is our capacity to govern keeping pace with demand? |
| Delegation Slope | How is delegation changing our future capacity to govern? |

## Testing a workload boundary

A payment office might process twice as many claims while its ability to stop erroneous transfers before settlement stays fixed. The ceiling concerns the volume it can safely undertake. The office can continue operating above it.

Repeat the workload test during a partial evidence outage. Estimate how much work can continue with independently verifiable records and how much requires a fallback route. A ceiling measured only with complete records may overstate the authority that can be sustained during disruption.

Document the version and operating conditions under which the workload boundary was tested. When a new integration makes commitments irreversible sooner, retest the limit against the shorter correction window before relying on an old capacity estimate.

Check the budget supporting the tested limit. A pilot staffed by borrowed specialists may establish technical feasibility without establishing a workload the institution can sustain once those reviewers leave.

Stress the same workload twice, first with isolated queues and then with a shared queue in which one decision can affect many tasks. Report the highest load at which every dependent action can still be stopped in time.

Find the first workload at which a downstream service misses its deadline. Faster intake can lower the fraction of people receiving timely relief.

Publish the arrival pattern alongside the volume ceiling. Compare dispersed work with synchronized bursts at the same daily total. Set separate operating conditions if the first missed remedy moves. See [Temporal Capacity Mismatch](temporal-capacity-mismatch.md).

## Practical check

Set remedy deadlines, rights and acceptable error limits before testing. Increase load in steps, including bursts and staff absence. Report the highest passing and first failing levels for each affected group. If every level passes, report a lower bound. If performance varies irregularly, report the tested ranges separately.

Proposed governance extension to the economic model in [Imas, Koh and Legg, *Organizing Intelligence* (2026)](https://arxiv.org/abs/2611.05417).

[Governability Gradient](gradient.md) · [Governance as productive capital](governance-as-productive-capital.md) · [Observability as a condition of delegation](observability-as-a-condition-of-delegation.md) · [Assurance expiration](assurance-expiration.md) · [Assurance affordability gap](assurance-affordability-gap.md) · [Emergent governance perimeter](emergent-governance-perimeter.md) · [Bottleneck displacement](bottleneck-displacement.md) · [Concept index](README.md)

## Research foundations

Queueing models connect workload, delay and review quality. Resilience research asks what happens when demand approaches or exceeds a system’s capacity.

Alvorada defines a limit by the first required protection an institution can no longer sustain, even if production continues to rise.

**Proposed operational limit.** A ceiling depends on task mix, deadlines, available resources and obligations. Estimate a range from comparable workloads that passed and failed.

### Selected references

- [Tan (2026). The Verification Bottleneck in AI-Accelerated Knowledge Work](https://doi.org/10.47760/OAJMR.2026.v02i09.001) · Zenodo v1, model abstract · [`AS-0135`](../bibliography/core-review/sources.md#as-0135)
- [Financial Conduct Authority (2021). Building Operational Resilience](https://www.fca.org.uk/publication/policy/ps21-3-operational-resilience.pdf) · PS21/3, impact tolerances and testing · [`AS-0429`](../bibliography/core-review/sources.md#as-0429)
- [Woods (2018). The Theory of Graceful Extensibility](https://ideas.repec.org/a/spr/envsyd/v38y2018i4d10.1007_s10669-018-9708-3.html) · Environment Systems and Decisions 38, abstract · [`AS-0157`](../bibliography/core-review/sources.md#as-0157)
- [Imas, Koh and Legg (2026). Organizing Intelligence](https://arxiv.org/abs/2611.05417) · Model and abstract · [`AS-0032`](../bibliography/core-review/sources.md#as-0032)

**Related case.** [Project Glasswing’s first six weeks](https://alvorada-ai.org/AC-0001.html) Which stages of repair would have to be measured before estimating a sustainable rate of discovery?

## Delegated oversight

Set authorization limits using demonstrated capacity at peak review demand. If independent checks remain untested at the proposed scale, restrict scope or stage the expansion until the institution can demonstrate timely intervention.

[Preston, Murray and Ginns, pp. 42–45](https://www.safer-ai.org/research/when-ai-checks-ai-a-governance-structure-for-recursive-self-improvement) · [Comparative analysis](../ALVORADA_RUNNING_ANALYSIS.md#when-governance-becomes-a-delegated-activity) · [Operational measures](../ALVORADA_GOVERNABILITY_INDEX.md#delegated-oversight)

<!-- reading path -->
**[Descriptive](../hierarchy/layers.md#descriptive)** · Locate the sustainable workload boundary under stated obligations.

[Prescriptive question](../hierarchy/layers.md#prescriptive) · What limit or fallback should apply beyond tested loads?

[Public introduction · 6 of 7](../hierarchy/introduction.md) · [Core framework](../hierarchy/README.md#f17) · Foundation · [Test G6.2](../instruments/G6.md)

**Subordinate concepts** · [Observability as a condition of delegation](observability-as-a-condition-of-delegation.md) · [Non-compensable governance conditions](non-compensable-governance-conditions.md)

**Related concepts** · [Reversibility](reversibility.md) · [Governance by construction](placement.md)

<details><summary>Applications and checks (1)</summary>

- [Demand and capacity drivers](drivers.md) — Vary workload, coupling, severity and retained expertise separately when estimating the ceiling. These are inputs to the same capacity comparison.

</details>
