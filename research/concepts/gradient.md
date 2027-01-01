# Governability Gradient

The Governability Gradient describes how the capacity to govern changes relative to the demand for governance over time.

The [Governability Ceiling](governability-ceiling.md) asks what workload is sustainable now. The [Delegation Slope](endogenous-governance-capacity.md) asks how delegation itself changes the institution’s abilities. Neither can be inferred from a time trend in coverage alone.

When capacity and demand are positive and comparable, divide capacity by demand at each date. The gradient over the interval is ln(final ratio / initial ratio), where ln denotes the natural logarithm. Divide by elapsed time to express it as a rate.

If a team can review 60 of 100 decisions in one period and 90 of 200 in the next, capacity rises by half while coverage falls from 60% to 45%. A positive gradient can also coexist with inadequate coverage.

| View | Demand side | Capacity side |
| --- | --- | --- |
| Epistemic | Production of claims and evidence | Independent verification |
| Normative | Production and interpretation of rules | Legitimate deliberation and withdrawal |
| Executive | Automated execution | Interruption, reversal and recovery |
| Custodial | Records generated and altered | Independent preservation |
| Internal | Capability deployed inside the institution | The institution’s own control |
| External | The institution’s reach and consequence | Outsiders’ power to evaluate and correct |

For evaluation renewal, count consequential decisions needing a current test and the subset covered by a discriminating, independently checked test before commitment. Keep the decision mix comparable. [METR’s account of benchmark saturation](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) motivates this measure. Its capability scores do not supply either count. If a test loses sensitivity, mark affected coverage as uncertain until a replacement is validated.

During a pause, report realized demand and potential demand at restart separately. For example, six pending changes may need six individual checks plus a combined test. Estimate how many checks would fall due in the same window under staged and simultaneous adoption. Label these as scenarios. Keep speculative demand out of the observed gradient and avoid counting the same checks again once they occur.

Keep the original growth measure. Alongside it report the least remaining capacity before binding deadlines over matched periods. An unchanged daily ratio can conceal a deteriorating ability to intervene within minutes. See [Temporal Capacity Mismatch](temporal-capacity-mismatch.md).

## Relative containment degradation

Containment can improve against a fixed challenge while covering a smaller share of the consequential situations an institution now faces. For example, a review team may stop 95 of 100 familiar errors, up from 90, yet stop only 10 of 50 newly encountered errors. Its success on the familiar set improved while overall coverage fell from 90% to 70%, assuming equal stakes and deadlines.

Keep a fixed comparison set and a changing set representative of current exposure. Report performance on each, with separate results by severity. [METR’s comparison of two assessments at Anthropic](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) motivates this distinction. Wider classifier coverage and less confidence in containment warrant retesting. The assessments lack the matched measurements needed to calculate a gradient.

## Whose capacity changes?

Track five perspectives separately. They overlap and cannot be added into one score.

| Perspective | Example of a matched comparison |
| --- | --- |
| Technical | Consequential faults corrected before effect among faults requiring correction |
| Organizational | Delegated operations stopped on time among those subject to valid cancellation |
| Epistemic | Material claims independently checked before reliance among claims requiring review |
| Democratic | Affected groups able to put alternatives to a decision before commitment among groups entitled to do so |
| Constitutional | Eligible challenges to the allocation of authority receiving an enforceable disposition within the review period |

These are possible coverage indicators. Estimate a rate only across comparable periods with defensible denominators. When constitutional changes are rare, reconstruct the decision history and report missing routes directly. A gain in technical control cannot compensate for the loss of a protected right.

## How productive growth changes demand

Suppose required corrective work follows $D=kC^{\alpha}$ over a specified interval, with stable positive $k$ and constant elasticity $\alpha$. Let $G$ be effective corrective capacity in units comparable to $D$, and let $g_X$ denote the growth rate of $X$ measured as the change in its natural logarithm per unit time. The gradient per unit time is then

$
\Gamma = g_G - \alpha g_C.
$

This conditional identity depends on the assumed demand relationship. If exposure per unit changes through $k$, subtract its growth rate as well. If the elasticity varies, return to directly measured demand or estimate a local relationship. Avoid inferring the sign of the gradient from a capability score alone.

A longer queue can accompany growth in completed work. [Chen and Stratton](https://fion.ac/jellyfish.pdf) observe faster growth in submissions than merges and longer waits. Count work requiring a decision before a deadline and independently verify which decisions remained effective. Merge speed alone cannot determine the sign of the gradient.

## Understanding and corrective power

Compare the share of findings people can explain with the share of consequential errors they can correct in time. Use distinct denominators. A community may understand more evidence yet lose its right to reopen decisions. An automatic safeguard may prevent more errors while fewer people can explain why it works. Report both trends before attributing one to the other.

The gradient describes movement. The ceiling identifies a workload boundary. A team can improve from 60 to 90 timely reviews per day and still miss obligations at a load of 100. Estimate capacity under the same severity mix and deadlines before comparing periods.

Use a consistent denominator. Ten times as many residual failures imply ten times the correction demand only if each requires comparable effort and timing. Estimate urgent and routine demand separately. Increasing reports after monitoring improves can otherwise make unchanged capacity appear to deteriorate.

Before computing the gradient, verify that capacity and demand cover the same decisions, deadlines and population at both dates. If incident detection changes, bound the result across plausible detection rates. Leave the direction unresolved if those bounds admit both improvement and deterioration.

Distinguish capacity borrowed from a live service from capacity retained by the institution. Estimate each under matched conditions and report both series. An improvement during normal operation can coexist with a shrinking ability to recover during an outage.

When previously isolated teams begin sharing consequential state, recalculate both demand and capacity across the connected activity. Report the original comparison separately. A change of perimeter can otherwise masquerade as a trend.

A public record can expand faster than the underlying activity when disclosure rules change. Reconstruct both periods under a common observation rule, or report the break in the series. National policy scores and service adoption percentages cannot substitute for matched demand and capacity.

Map the gradient across sites using the same model. Differences in connectivity, language and local authority can create different limits on safe delegation.

For a national service, track access, adaptation, verification and independent production separately. Estimate how review demand and capacity change as use spreads. Low occupational exposure says little about how quickly an export shock could overwhelm local correction.

For a cross-border risk, compare growth in consequential events with growth in jointly verified interventions before the deadline. Separate each country’s performance from the time lost between them.

For high-volume payments compare exposure accumulated per minute with the amount operators can contain and restore before settlement. Measure the whole chain under peak load.

Measure time from discovery to an enforceable remedy alongside evaluation throughput. An expanding queue of confirmed findings awaiting authority can consume the intervention window.

Report current sufficiency separately from trend. A district adding reviewers faster than demand grows can still miss remedy deadlines. A fully staffed district may meet them today while its margin shrinks.

Compare growth in consequential uses with the number that independent reviewers can assess before commitment. Record whether a growing backlog reflects scarce specialists, missing evidence or slower authority to act.

## Practical check

Track a stable workflow and matched exposures. Report unknown or zero components directly. Separate internal and external views, plus authority and custody diagnostics. Never sum overlapping exposures.

[Demand and capacity drivers](drivers.md) · [Diverging capabilities](divergence.md) · [Evaluation frontier exhaustion](evaluation-frontier-exhaustion.md) · [Capability overhang](capability-overhang.md) · [Asymmetric governability](asymmetric-governability.md) · [Governance demand elasticity](governance-demand-elasticity.md) · [Understanding Gradient](understanding-gradient.md) · [Governability Ceiling](governability-ceiling.md) · [Residual exposure growth](residual-exposure-growth.md) · [Governability measurement asymmetry](governability-measurement-asymmetry.md) · [Delegation Slope](endogenous-governance-capacity.md) · [Emergent governance perimeter](emergent-governance-perimeter.md) · [Evidence availability asymmetry](evidence-availability-asymmetry.md) · [Contextual fit](contextual-fit.md) · [Exposure–Vulnerability Divergence](exposure-vulnerability-divergence.md) · [Implementation Asymmetry](implementation-asymmetry.md) · [Termination Propagation](termination-propagation.md) · [Intervention Compellability](intervention-compellability.md) · [Minimum Viable Governance Capacity](minimum-viable-governance-capacity.md) · [Evaluation Sovereignty](evaluation-sovereignty.md) · [Concept index](README.md)

## Research foundations

Governance theory examines the fit between a governing institution and its responsibilities. Resilience and queueing models explain why more capacity can coexist with longer delays.

Alvorada compares the change in effective oversight capacity with the change in demand for that oversight over matched periods.

**Proposed comparative measure.** The comparison requires consistent work units, deadlines and quality standards. A single backlog cannot establish the direction of change.

### Selected references

- [Kooiman (2016). Interactive Governance and Governability](https://repub.eur.nl/pub/99495/) · Chapter summary, pp. 29–50 · [`AS-0326`](../bibliography/core-review/sources.md#as-0326)
- [Woods (2018). The Theory of Graceful Extensibility](https://ideas.repec.org/a/spr/envsyd/v38y2018i4d10.1007_s10669-018-9708-3.html) · Environment Systems and Decisions 38, abstract · [`AS-0157`](../bibliography/core-review/sources.md#as-0157)
- [Tan (2026). The Verification Bottleneck in AI-Accelerated Knowledge Work](https://doi.org/10.47760/OAJMR.2026.v02i09.001) · Zenodo v1, model abstract · [`AS-0135`](../bibliography/core-review/sources.md#as-0135)

**Related case.** [Project Glasswing’s first six weeks](https://alvorada-ai.org/AC-0001.html) Which measures of discovery and repair have comparable denominators and observation periods?

## Delegated oversight

Calculate separate trends for initial screening, escalation, independent judgment and effective intervention. A faster first stage can increase the queue at the next stage. Compare end-to-end completion before the consequence at a fixed review standard.

[Preston, Murray and Ginns, pp. 27–29, 45](https://www.safer-ai.org/research/when-ai-checks-ai-a-governance-structure-for-recursive-self-improvement) · [Comparative analysis](../ALVORADA_RUNNING_ANALYSIS.md#when-governance-becomes-a-delegated-activity) · [Operational measures](../ALVORADA_GOVERNABILITY_INDEX.md#delegated-oversight)

## Which stage sets the pace?

Compare growth in commitments with the capacity to plan, verify and repair them. Include new demand induced by cheaper production and work deferred to later periods.

<!-- reading path -->
**[Descriptive](../hierarchy/layers.md#descriptive)** · Compare changes in capacity relative to demand over a consistent interval.

[Explanatory question](../hierarchy/layers.md#explanatory) · Which change in workload or protection accounts for the trend?

[Public introduction · 2 of 7](../hierarchy/introduction.md) · [Core framework](../hierarchy/README.md#f18) · Foundation

**Subordinate concepts** · [Intervention margin](timing.md)

<details><summary>Applications and checks (6)</summary>

- [Coordination–governability divergence](coordination-governability-divergence.md) — Compare growth in coordinated work with growth in the ability to control it.
- [Corrective information bottleneck](corrective-information-bottleneck.md) — Compare the rate of incoming warnings with the ability to distinguish different required responses.
- [Bottleneck displacement](bottleneck-displacement.md) — Track the next queue after relieving a constraint.
- [Verification bottleneck](verification.md) — Compare sustainable throughput across production, verification, authorization and execution.
- [Epistemic exposure divergence](epistemic-exposure-divergence.md) — Compare growth in consequences with growth in independent knowledge available to justify them.
- [Understanding Gradient](understanding-gradient.md) — Compare the rate of new findings with the rate of independent assimilation.

</details>

<details><summary>Former terms and source notes</summary>

[Cognitive rebound and restraint](rebound.md) · [Automation debts](debt.md) · [Diverging capabilities](divergence.md) · [Software singularity](software-singularity.md)

</details>
