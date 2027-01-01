# Research lineage

Use this index to follow an external work into a case, see how a concept is applied, or inspect the edit that changed the argument.

| Starting point | Where to look |
|---|---|
| Where did the concept come from? | [Consolidated assessment](assessment.md) · [Origin assessments](provenance.csv) · [How to read them](#concept-origins) |
| What changed and why? | [Analysis timeline](timeline.md) · [Running analysis](../ALVORADA_RUNNING_ANALYSIS.md) |
| What does a case tell us? | [43 case applications](applications.md) · [Case evidence](../bibliography/cases.md) |
| Which work underlies a concept? | [Concept index with citations and revisions](concepts.csv) · [Definitions](../concepts/README.md) |
| Where was a publication used? | Find its ID in the [external register](../bibliography/register/sources.csv), then search the [source index](sources.csv). |
| Which cases use the same evidence? | [Case index](cases.csv) · [Source index](sources.csv) |
| What is the evidence for a connection? | [Typed relationships](relationships.csv) · [Case interpretations](applications.csv) · [Other comparisons](comparisons.csv) · [Revision records](changes.csv) |

## Additions after the 256-concept review

The [Firefly analysis](../ALVORADA_RUNNING_ANALYSIS.md#when-independent-agents-act-at-once) adds two research-derived entries and two applications. Temporal Capacity Mismatch and Behavioral Independence Deficit have an initial S2 classification pending separate adversarial comparison. The historical review covers 136 syntheses and its 72 operationalizations retain their original mapping.

The [policy response review](../bibliography/reviews/warnings-and-policy.md) adds an S3 timing diagnostic and an S2 application of focusing events. The historical register covers 262 keys, including 140 syntheses. The [active register](../hierarchy/concepts.csv) counts 95 concepts. The [third consolidation](../hierarchy/third-pass.md) keeps 114 applications under their original keys. The [consolidation register](../hierarchy/merged.csv) preserves 53 former keys with their individual evidence histories. A source for a specific application need not support the entire parent concept. The earlier assessments remain historical snapshots.

## Synthesis contributions

[Nine practical instruments](../instruments/README.md) combine the 73 S3 entries into 27 tests. Use the [mapping](../instruments/mapping.csv) to trace each test back to its concepts and source IDs.

[Consolidated counts](assessment.md#contribution-of-the-136-syntheses) · [Classifications and reasons](syntheses.csv) · [Adversarial review](synthesis-review.md)

Maintain one row per synthesis in `syntheses.csv`. Keep the initial reading separate from the final judgment. For a targeted comparison record the works, the overlap, the remaining contribution and a test that could weaken the claim. The relation `tested_against` records a literature comparison. A work can separately have informed the formulation. Use `concept_key` to join the historical evidence in `provenance.csv`.

## Concept origins

The [consolidated assessment](assessment.md) covers all 256 concepts in the December 2026 snapshot. The [provenance register](provenance.csv) gives the classification, confidence, formative works and reasoning for each. The [eight revised assessments](https://github.com/cogno-us/cognous-institutional-governance/blob/965b8bc7ca0aaec58da2d836666b42c654ce951d/research/lineage/assessment.md#the-eight-revised-assessments) document the previous reconstruction. A future blank means unassessed. An unresolved entry means the evidence was examined and did not settle the question.

| Classification | December snapshot | Basis |
|---|---:|---|
| Distinctive formulation | 8 | The specific combination, measure or protocol appears distinctive within the comparison set. |
| Adaptation | 16 | Alvorada translates a known mechanism into an AI governance test or procedure. |
| Established precedent | 13 | Earlier literature supplies the central mechanism or test. |
| Research-derived | 83 | An identifiable external work supplied the central idea or observation from which the concept was drawn. This includes incident evidence and commentary. |
| Synthesis | 136 | The formulation combines an earlier argument with outside evidence or adapts an established principle to a specific governance problem. |
| Unresolved | 0 | Related language or examples survive, but the transition to the present definition is missing or ambiguous. |

Only the 37 entries originally classified as Alvorada formulations received this comparison. `development_classification`, `confidence` and `rationale` preserve the historical assessment. `classification` gives the current judgment. `comparison_sources` and `literature_assessment` document credit. `practical_rank` measures editorial priority for enterprise AI governance. The `compared_with` relation links each [comparison work](../bibliography/prior-literature.md) to a concept without asserting direct influence.

Confidence concerns the reconstruction of each concept’s development. The assessments establish neither scholarly priority nor individual authorship. High confidence indicates an explicit formulation or attribution. Moderate confidence indicates a reconstruction across related passages. Limited evidence leaves the origin open. A publication can motivate a hypothesis without validating it.

**Two examples illustrate the distinction.** [Governance demand elasticity](../concepts/governance-demand-elasticity.md) appeared in the scaling argument before AR-014 created the standalone note. [Asymmetric recursive development](../concepts/asymmetric-recursive-development.md) arose from the analysis of Jones and colleagues (AS-0022) in that same revision. Assigning every concept added in AR-014 to the paper would erase that difference.

Search [concepts.csv](concepts.csv) by key to compare classification, formative works, applications and file history. Search [sources.csv](sources.csv) by AS identifier to follow a work in reverse. The relation `informed_formulation` records an editorial attribution to a specific formative work, including a substantive refinement in a synthesis. Later examples alone do not qualify. A synthesis can draw on a general principle or a discussion whose precise source is unavailable. Its rationale records the basis without inventing a source ID.

Revise `provenance.csv` when stronger evidence appears. Preserve the concept key and explain what changed in the commit. The builder validates the classifications, keys and source IDs and regenerates both directions. It never derives an origin from term overlap or a shared commit. Private evidence locators remain outside the repository.

## A worked example

**AS-0015** identifies Anthropic’s study of multi-agent governance. [Case 13](../ALVORADA_AUTHORITY_CASES.md#c13) draws on it and on a separate workload account, AS-0073. The number of permission requests in the workload account cannot tell us how often a rule persisted after withdrawal.

The [earlier comparison](https://github.com/cogno-us/cognous-institutional-governance/commit/1c085797175e74643aaf93ca9ea2d18fdb5804dd) already cited AS-0015. [AR-032](https://github.com/cogno-us/cognous-institutional-governance/commit/59dc8dd8fcab77165ac3db673c33301df91c55d3) revisited the study, expanded C13 and added eight concept files. Two questions now have separate tests. [Unauthorized rule formation](../concepts/unauthorized-rule-formation.md) asks how a local choice acquired wider force. [Revocation propagation](../concepts/revocation-propagation.md) asks how to verify withdrawal wherever the rule took effect.

The [running analysis](../ALVORADA_RUNNING_ANALYSIS.md#how-agent-teams-make-and-retire-rules) distinguishes operational accounts from simulations. The eight interpretations belong to Alvorada. A source need not name a concept for a case to illustrate it.

## Reading the evidence

- **Direct references.** `cites` means a Markdown URL resolves to a registered primary or related locator. `bibliography` records a case assignment in the source register. A case can cite its evidence through a separate record. `links_concept` and `mentions` record explicit links to concepts and textual case references in the running analysis.
- **Interpretation.** `comparison_lens` comes from the case comparison table. `applies` and `interpreted_through` are analytical judgments. Read the matching application or comparison for the question and its limits. An application joins one case, one source and one or more concepts. Do not combine every source in a case with every concept in that case.
- **Revision evidence.** `AR-` entries describe 32 selected historical commits, including concept-only changes. `added_citation` records a registered URL in added lines of the running analysis, including rewritten lines. `created_file` and `edited_file` describe concept notes changed in that commit. They establish repository history. They do not establish intellectual priority or direct influence. `case_focus` is an editorial selection. `analysis_section` locates the current discussion.
- **Independence.** C12 and C31 examine the same incident. Two cases, two documents or two citations can still describe one observation.
- **Keys.** Source IDs are permanent. Cases use C01–C43 and successors. A concept key is the filename stem under `research/concepts/`. Preserve it when revising the title. Section names are navigation labels. If a heading changes, update the associated section field in the historical register.
- **Gaps.** Empty cells mean the relevant link has not been established. In the initial release 138 of 297 sources had a mapped use, including all 59 reviewed works. Of 256 concepts, 143 cited registered sources directly and 177 had a citation or an explicit interpretation. All 256 had a file-creation record. A shared commit alone does not close a source gap.

## Automatic updates

The [GitHub workflow](../../.github/workflows/alvorada-lineage.yml) runs after relevant pushes to main and can be run on demand. It checks citations, reads new first-parent Git changes, rebuilds the indexes and commits changed outputs only. It needs full history and permission to write generated files on main. It does not send documents to a model or change review status.

New events receive a G- key derived from the Git commit. Automatic entries record observed file edits, cases changed and citations in added lines. They leave causal interpretation open. Add a supported comparison to `comparisons.csv`, or a case-specific one to `applications.csv`, when the reasoning changes. Preserve existing IDs. Unknown external URLs stop generation until the work or its alternate locator appears in the [source register](../bibliography/register/README.md).

Run from the repository root with Python 3.10 or later.

```sh
python3 research/bibliography/register/check.py
python3 research/lineage/build.py --git
python3 research/lineage/build.py --git --check
```

With a source snapshot, omit `--git` to rebuild from the recorded events. Use `--check` alone to check reproducibility without writing. Generated files contain repository evidence and editorial interpretations only.

## Public references and case illustrations

The [publication map](../bibliography/core-review/references.csv) records selected references and their roles before the December 2026 publication review. Publishing a reference adds a citation. Only historical evidence can establish that it informed the original formulation. The relation `illustrated_by_public_case` points to an AC identifier on the public site. It does not imply a shared number with a working case, an empirical test or an additional external source.
