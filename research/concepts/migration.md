# Verification migration

Application of [Levels of correctness](correctness.md) · [Test G9.1](../instruments/G9.md)

Reassess specification and validation when mechanical checking becomes cheaper.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

As one checking task becomes cheap, selecting the right specification or validating assumptions can become more important. A larger share of specification errors can be a mechanical effect of fewer implementation errors.

| Automated | Possible next constraint |
| --- | --- |
| Code generation | Is the code right? |
| Test generation | Are the tests adequate? |
| Proof generation | Is the specification right? |
| Specification generation | Does it preserve intent? |
| Interpreting intent | Is this the right objective? |
| Automating governance | Who governs the governing system? |

## Practical check

Compare absolute frequency, severity and time spent by layer before and after automation. A shift in percentages alone cannot show a new bottleneck.

[Proof reuse and abstraction](proof.md) · [Levels of correctness](correctness.md) · [Concept index](README.md)

</details>
