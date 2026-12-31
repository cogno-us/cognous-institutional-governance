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

<!-- reading path -->
[Core framework](../hierarchy/README.md#f07) · Subordinate concept · Under [Institutional Self-Correction](loops.md) · Also informs [Authority Drift](substitution.md) · [Test G1.1](../instruments/G1.md)

An investigation must distinguish faulty execution, a mistaken specification and a rule adopted without legitimate authority. Each calls for a different correction.
