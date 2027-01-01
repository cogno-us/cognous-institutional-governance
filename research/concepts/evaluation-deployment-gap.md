# Evaluation–deployment gap

Application of [Contextual validity of evaluation](contextual-validity-of-evaluation.md)

Compare predicted with observed performance under deployment conditions.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

An evaluation supports a prediction about performance in use. The gap is the difference between that prediction and observed behavior under deployment conditions. It can run in either direction. A change in users, permissions or time pressure can produce a gap even when the system cannot recognize a test.

A document assistant may identify exceptions in clean files but miss them in scans. Conversely, experienced staff may catch mistakes that an isolated benchmark counts as final failures.

Before deployment, state how large a difference would reopen authorization and which cases warrant immediate restriction. A new permission can invalidate a prior evaluation even before enough field cases accumulate to estimate the gap.

Repeat the comparison within language and accessibility groups. Changes in the mix of users can shift overall accuracy even if no group’s performance changes. An unchanged average can also conceal a new failure in a small group.

Separate a test that omitted local conditions from a deployment that later changed. The former requires new evidence about the intended setting, the latter requires checking what changed.

## Practical check

Preserve the version, task definition and scoring rule. Compare like cases in a test and a shadow deployment. Vary one condition at a time and record both model errors and final decisions. Report missing outcomes and sampling uncertainty before attributing a cause.

Source — [*International AI Safety Report 2026*, §3.1](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026).

[Evaluation awareness asymmetry](evaluation-awareness-asymmetry.md) · [Assurance expiration](assurance-expiration.md) · [Population-specific assurance](population-specific-assurance.md) · [Contextual validity of evaluation](contextual-validity-of-evaluation.md) · [Concept index](README.md)

</details>
