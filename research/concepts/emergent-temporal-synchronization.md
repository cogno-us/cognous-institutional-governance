# Emergent Temporal Synchronization

Agents that choose their own schedules can concentrate actions in the same interval without a joint plan. They may independently favor the same minute, respond to a common signal or copy times they observe. A fixed batch release by a central scheduler creates a different mechanism.

[Shaier and Peleg, *The Firefly Effect* (v1)](https://arxiv.org/html/2612.46851v1), §§4.3–4.4, compared genuine and scrambled peer timestamps. With Mistral-7B, 41 of 50 agents still converged on the busiest minute under scrambling. With Qwen3-0.6B the corresponding count rose from seven under scrambling to 25 with true timestamps. Some models showed less concentration with real timestamps.

## Practical check

Record chosen, queued and executed times separately. Compare isolated schedules with scrambled and real peer histories under the same clock and task mix. Repeat with staggered starts. Report peak counts and shares at several window widths. A peak appearing only after execution points to the scheduler. A peak without missed obligations establishes concentration alone.

[Temporal Capacity Mismatch](temporal-capacity-mismatch.md) · [Selective coupling](coupling.md) · [Timing tests](../ALVORADA_GOVERNABILITY_INDEX.md#timing-and-shared-capacity) · [Concept index](README.md)

<!-- reading path -->
**[Explanatory](../hierarchy/layers.md#explanatory)** · Test how independent scheduling choices concentrate activity in time.

[Descriptive question](../hierarchy/layers.md#descriptive) · What clustering remains after removing fixed batch effects?

[Research corpus](../hierarchy/README.md#f11) · Peripheral · Under [Compositional governability](composition.md)
