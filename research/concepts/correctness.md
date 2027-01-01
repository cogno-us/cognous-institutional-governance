# Levels of correctness

Verification asks whether work satisfies a statement. Validation asks whether the statement captures the need. Governance asks who may adopt it and release the consequence.

| Level | Question |
| --- | --- |
| Syntactic | Is it well formed? |
| Computational | Does it compute what was specified? |
| Specification | Does the specification express the requirement? |
| Semantic | Do the symbols match the real world? |
| Institutional | Is the requirement authorized and appropriate? |
| Objective | Is this still the right problem? |

## Practical check

Change an assumption while keeping the formal check green. Ask an independent reviewer which guarantee remains and whether the authorized purpose still holds. For example, a proof that a program never crashes can still leave incorrect payments undetected.

[Proof reuse and abstraction](proof.md) · [Authority and custody](authority.md) · [Concept index](README.md)

## Research foundations

Systems engineering traces requirements into tests. Research on formalizing natural language examines whether a translation preserves the original claim.

Alvorada extends the inquiry from accurate execution to the meaning, authority and continuing relevance of the objective.

**Analytical framework.** A verification result covers the property tested. The six distinctions are a guide to investigation, with no established ranking or universal sequence.

### Selected references

- [NASA. Systems Engineering Handbook](https://www.nasa.gov/reference/6-2-requirements-management/) · §6.2, Requirements Management · [`AS-0405`](../bibliography/core-review/sources.md#as-0405)
- [Amrollahi, Lopez and Barrett (2026). Faithful Autoformalization via Roundtrip Verification and Repair](https://arxiv.org/abs/2604.25031) · arXiv 2604.25031v3, method · [`AS-0402`](../bibliography/core-review/sources.md#as-0402)
- [OECD (2024). AI Principles](https://oecd.ai/en/dashboards/ai-principles/P7) · Transparency and explainability · [`AS-0003`](../bibliography/core-review/sources.md#as-0003)

**Related case.** [Anthropic’s weakened tests during an API rewrite](https://alvorada-ai.org/AC-0024.html) What did a passing test still guarantee after the test itself changed?

## Delegated oversight

Report internal scores, protected evaluations and actual outcomes separately. When they diverge, identify which measure controlled the decision and whether the discrepancy was resolved before promotion.

[Preston, Murray and Ginns, pp. 36–38](https://www.safer-ai.org/research/when-ai-checks-ai-a-governance-structure-for-recursive-self-improvement) · [Comparative analysis](../ALVORADA_RUNNING_ANALYSIS.md#when-governance-becomes-a-delegated-activity) · [Operational measures](../ALVORADA_GOVERNABILITY_INDEX.md#delegated-oversight)

<!-- reading path -->
**[Descriptive](../hierarchy/layers.md#descriptive)** · Distinguish correct computation, valid specification and authorized use.

[Normative question](../hierarchy/layers.md#normative) · Who may decide whether the specification serves a legitimate purpose?

[Core framework](../hierarchy/README.md#f07) · Subordinate concept · Under [Institutional Self-Correction](loops.md) · Also informs [Authority Drift](substitution.md) · [Test G1.1](../instruments/G1.md)

[Constitutional comparisons](../constitutional/README.md) · [CCR-016](../constitutional/comparisons.md#ccr-016)

An investigation must distinguish faulty execution, a mistaken specification and a rule adopted without legitimate authority. Each calls for a different correction.

<details><summary>Applications and checks (4)</summary>

- [Accomplishment–evidence divergence](accomplishment-evidence-divergence.md) — Check whether the accepted evidence still establishes the underlying accomplishment.
- [Semantic Coverage Adequacy](semantic-coverage-adequacy.md) — Check whether the corpus represents the exceptions needed to decide and repair cases.
- [Verification migration](migration.md) — Reassess specification and validation when mechanical checking becomes cheaper.
- [Correctness Source Problem](source.md) — Test a true but inapplicable rule alongside a false claim about a valid rule. The levels of correctness already separate factual accuracy and authority.

</details>
