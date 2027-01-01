# Corrective information bottleneck

Application of [Governability Gradient](gradient.md) · [Test G6.2](../instruments/G6.md)

Compare the rate of incoming warnings with the ability to distinguish different required responses.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

A corrective information bottleneck arises when material warnings arrive faster than an institution can distinguish the cases that require different responses. An individual warning may be accurate and easy to verify while the volume makes timely interpretation impossible.

For example, a benefits office processes every appeal by the end of the week. It still misses urgent cases if reviewers cannot distinguish interruptions to essential payments before the next payment date. An empty queue can conceal this failure.

Measure the warnings that never enter the queue. Give reviewers a way to record a suspected error before supplying a replacement. Sample accepted cases independently to see whether a shorter queue reflects fewer problems or a higher cost of reporting.

Track unresolved validation work alongside incoming alerts. A warning queue can shrink when staff close tickets while leaving the contested premise in circulation. Sample closed cases and check whether downstream decisions still rely on it.

Hold the warning content and daily count fixed. Vary arrival spacing and check whether urgent cases remain distinguishable in time. Compare ingestion delays with interpretation delays. See [Temporal Capacity Mismatch](temporal-capacity-mismatch.md).

## Practical check

Use comparable batches with known urgent cases. Hold the deadlines and reviewer hours fixed while varying the number of routine alerts. Measure correct decisions before the deadline, unnecessary escalation and time spent reconstructing context. Repeat with more review capacity. If decisions remain poor at low volume, examine the evidence and decision rules before attributing the loss to overload.

[Verification bottleneck](verification.md) · [Selection and hidden errors](selection.md) · [Governance signal attrition](governance-signal-attrition.md) · [Corrective friction asymmetry](corrective-friction-asymmetry.md) · [Verification debt](verification-debt.md) · [Concept index](README.md)

</details>
