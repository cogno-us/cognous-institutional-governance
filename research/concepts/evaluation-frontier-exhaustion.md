# Evaluation frontier exhaustion

Evaluation frontier exhaustion occurs when an institution runs short of tasks that distinguish relevant levels of performance, represent the decisions it faces and have outcomes it can verify independently before a decision is due.

A test can reach its ceiling while adequate alternatives remain available. Conversely, an evaluator may have thousands of difficult problems but no way to judge the answers that matter for deployment.

[METR’s November 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) describes how models saturated its TH1.1 suite within a year. For 34 new tasks with time and score targets, successful human runs supplied three baselines. Researchers estimated the other 31. Estimating human effort introduces uncertainty about relative speed even when the answer itself is easy to check.

Ask which decisions the benchmark still supports. A test that can no longer rank high performers might still detect regressions. Retain that narrower use while retiring claims about performance outside its tested range.

## Practical check

Choose a fixed set of consequential decisions. At each release, count how many still have a representative test that distinguishes plausible alternatives and an independent way to verify the outcome. Record when each test ceased to discriminate and when a validated replacement became available. If replacements arrive before decisions are due and preserve coverage, a saturated suite alone gives little reason to infer exhaustion.

[Verification bottleneck](verification.md) · [Governability Gradient](gradient.md) · [Governance measurement recursion](governance-measurement-recursion.md) · [Assurance expiration](assurance-expiration.md) · [Concept index](README.md)

<!-- reading path -->
**[Descriptive](../hierarchy/layers.md#descriptive)** · Assess the remaining supply of discriminating, relevant and verifiable tasks.

[Explanatory question](../hierarchy/layers.md#explanatory) · Why is the supply of useful tests shrinking?

[Research corpus](../hierarchy/README.md#f18) · Peripheral · Under [Governability Gradient](gradient.md)
