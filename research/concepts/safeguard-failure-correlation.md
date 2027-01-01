# Safeguard failure correlation

Application of [Correlated verification](correlated-verification.md) · Within [Epistemic independence](independence.md) · [Test G3.3](../instruments/G3.md)

Measure joint misses directly before crediting multiple safeguards.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

Several controls can miss the same violation because they share a source, interpretation or dependency. If each of three checks misses 10% of violations in the same population, the joint miss rate is 0.1% under mutual independence and 10% if all miss exactly the same cases. Pairwise correlations alone need not determine the joint rate.

For example, two approval systems can enforce the same obsolete copy of a policy perfectly.

## Practical check

Replay the same independently adjudicated cases through each control in isolation and through the full sequence. Include cases an earlier layer would normally block. Compare joint misses with the independence estimate within severity groups. Replace the shared source and repeat.

Related evidence for this proposed governance test — [*International AI Safety Report 2026*, §3.3](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026).

[Epistemic independence](independence.md) · [Concept index](README.md)

</details>
