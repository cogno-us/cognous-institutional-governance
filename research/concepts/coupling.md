# Selective coupling

Coordinate shared constraints, isolate independent failure paths and make handoffs explicit. The number of possible pairs is an upper bound on connections, not a prediction of harm.

| Coupling | Shared element |
| --- | --- |
| Operational | Triggers and tools |
| Epistemic | Sources, summaries, models |
| Resource | Budgets, quotas, reviewers |
| Authority | Permissions, delegations, owners |
| Temporal | Deadlines that bind several steps together |

## Practical check

Disable one shared dependency in a simulation. Identify which decisions and recovery paths fail together. Check whether greater separation creates a new coordination failure.

[Compositional governability](composition.md) · [Correlated judgment failure](correlation.md) · [Concept index](README.md)

*Source map* — §13.2, §13.4.
