# Selective coupling

Coordinate shared constraints, isolate independent failure paths and make handoffs explicit. The number of possible pairs is an upper bound on connections, not a prediction of harm.

| Coupling | Shared element |
| --- | --- |
| Operational | Triggers and tools |
| Epistemic | Sources, summaries, models |
| Resource | Budgets, quotas, reviewers |
| Authority | Permissions, delegations, owners |
| Temporal | Deadlines that bind several steps together |

Choose the smallest shared obligation that permits timely action. Two states may keep separate approval rules while agreeing on incident thresholds, acknowledgment deadlines and a route to correct a mistaken warning.

A common clock can couple workloads without connecting the actors directly. Shift start times while preserving deadlines to distinguish clock effects from dependence on shared messages. See [Emergent Temporal Synchronization](emergent-temporal-synchronization.md).

## Practical check

Disable one shared dependency in a simulation. Identify which decisions and recovery paths fail together. Check whether greater separation creates a new coordination failure.

[Compositional governability](composition.md) · [Correlated judgment failure](correlation.md) · [Governance Interoperability](governance-interoperability.md) · [Concept index](README.md)

<!-- reading path -->
[Research corpus](../hierarchy/README.md#f11) · Peripheral · Under [Compositional governability](composition.md)
