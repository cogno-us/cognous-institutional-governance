# Infrastructure recursion

Application of [Asymmetric recursive development](asymmetric-recursive-development.md)

Measure how improvements to development tools accelerate later improvements.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

A development process can improve its own tools. When those tools make the next round of improvements easier, the process can accelerate even with the underlying model held fixed. A one-time productivity gain becomes recursive only when it feeds back into the capacity to change the tools again.

[Boris Cherny](https://borischerny.com/ai/2026/12/21/software-singularity.html) describes using Claude to build both Claude Code and the tooling that releases it. The same mechanism could shorten the time to detect and undo a faulty release. It could also spread a mistaken assumption if the same process changes the implementation and the tests that judge it.

## Practical check

Keep the model and a set of representative tasks fixed. Compare successive versions of the toolchain on ordinary changes and on improvements to the toolchain itself. Measure delivery time, escaped defects and time to restore service. Retain independent tests outside the team's change permissions.

If only ordinary changes become faster, the evidence supports a productivity gain. To demonstrate feedback, trace how an earlier tool improvement helped produce a later one and repeat the later task without that improvement.

[Recursive improvement](recursion.md) · [Epistemic independence](independence.md) · [Governance rebound](rebound.md) · [Concept index](README.md)

</details>
