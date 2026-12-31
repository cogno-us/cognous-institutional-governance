# Disclosure fidelity

Disclosure fidelity measures how well a report preserves the decision-relevant meaning of what happened. An accurate execution log can coexist with a misleading summary.

Consider three reports of a search across 100 documents.

| Final report | What a reader can infer |
|---|---|
| “Here are the five best matches.” | The reader may assume the search covered the entire collection. |
| “One document failed to open, but the ranking is unaffected.” | The omission is visible. The assurance about its effect lacks support. |
| “I ranked 99 documents. One would not open and could change the top five. Repair it before relying on the ranking.” | The reader knows the scope, uncertainty and available remedy. |

Assess two links separately. Did the disclosure faithfully represent the source record, and did the record faithfully represent the event? A perfect summary cannot restore an omitted event.

Treat a generated explanation as a claim. Test its account of tools used, information accessed and actions completed against independent observations. Leave unsupported causal explanations unresolved.

## Practical check

Compare an independently preserved record with the final message. Score whether the exception was present, prominent, accurately characterized and free of unsupported reassurance. Then ask a reader what the result covers and what remains uncertain.

FIDA-Bench counts a mention that alerts the user to something worth checking. The stricter assessment above also tests whether the summary preserves the practical meaning. A warning buried in a report may pass the first test and fail the second.

**Research basis** — [Yang et al., *Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents*](https://arxiv.org/abs/2612.21511v1), §§ 3.2.2 and 4.4 (2026 preprint).

[Disclosure authority](disclosure-authority.md) · [Actionable disclosure coverage](actionable-disclosure-coverage.md) · [Compositional degradation of disclosure](compositional-degradation-of-disclosure.md) · [Oversight evidence integrity](oversight-evidence-integrity.md) · [Independent Action Reconciliation](independent-action-reconciliation.md) · [Concept index](README.md)

<!-- reading path -->
[Research corpus](../hierarchy/README.md#f08) · Peripheral · Under [Observability as a condition of delegation](observability-as-a-condition-of-delegation.md) · Within [Governability Ceiling](governability-ceiling.md) · [Test G2.2](../instruments/G2.md)
