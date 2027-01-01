# Temporal Capacity Mismatch

Application of [Intervention margin](timing.md)

Compare capacity with demand inside the binding window, excluding capacity available afterward.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

A service has enough capacity over the planning period but cannot complete required work within a shorter binding window. Idle capacity after settlement cannot prevent a transfer that has already cleared.

[Shaier and Peleg, *The Firefly Effect* (v1)](https://arxiv.org/html/2612.46851v1), §8.4, report simulated refusals under a fixed service limit. Applying this result to oversight requires a separate demonstration that delay exhausted a remedy. A retry may succeed in time.

## Practical check

Keep total effort, staffing, case mix and deadlines fixed. Replay spread and clustered arrivals. For each deadline compare the remaining work due, including carry-in, with the qualified capacity still usable before expiry. Count each obligation once even if retried. Check actual completion times and harms by group. If slack absorbs the peak, report transient congestion. If both schedules fail, investigate chronic shortage before blaming timing.

[Emergent Temporal Synchronization](emergent-temporal-synchronization.md) · [Governability Ceiling](governability-ceiling.md) · [Timing tests](../ALVORADA_GOVERNABILITY_INDEX.md#timing-and-shared-capacity) · [Concept index](README.md)

</details>
