# Research lineage

Use this index to follow an external work into a case, see how a concept is applied, or inspect the edit that changed the argument.

| Starting point | Where to look |
|---|---|
| What changed and why? | [Analysis timeline](timeline.md) · [Running analysis](../ALVORADA_RUNNING_ANALYSIS.md) |
| What does a case tell us? | [42 case applications](applications.md) · [Case evidence](../bibliography/cases.md) |
| Which work underlies a concept? | [Concept index with citations and revisions](concepts.csv) · [Definitions](../concepts/README.md) |
| Where was a publication used? | Find its ID in the [external register](../bibliography/register/sources.csv), then search the [source index](sources.csv). |
| Which cases use the same evidence? | [Case index](cases.csv) · [Source index](sources.csv) |
| What is the evidence for a connection? | [Typed relationships](relationships.csv) · [Case interpretations](applications.csv) · [Other comparisons](comparisons.csv) · [Revision records](changes.csv) |

## A worked example

**AS-0015** identifies Anthropic’s study of multi-agent governance. [Case 13](../ALVORADA_AUTHORITY_CASES.md#c13) draws on it and on a separate workload account, AS-0073. The number of permission requests in the workload account cannot tell us how often a rule persisted after withdrawal.

The [earlier comparison](https://github.com/cogno-us/cognous-institutional-governance/commit/1c085797175e74643aaf93ca9ea2d18fdb5804dd) already cited AS-0015. [AR-032](https://github.com/cogno-us/cognous-institutional-governance/commit/59dc8dd8fcab77165ac3db673c33301df91c55d3) revisited the study, expanded C13 and added eight concept files. Two questions now have separate tests. [Unauthorized rule formation](../concepts/unauthorized-rule-formation.md) asks how a local choice acquired wider force. [Revocation propagation](../concepts/revocation-propagation.md) asks how to verify withdrawal wherever the rule took effect.

The [running analysis](../ALVORADA_RUNNING_ANALYSIS.md#how-agent-teams-make-and-retire-rules) distinguishes operational accounts from simulations. The eight interpretations belong to Alvorada. A source need not name a concept for a case to illustrate it.

## Reading the evidence

- **Direct references.** `cites` means a Markdown URL resolves to a registered primary or related locator. `bibliography` records a case assignment in the source register. A case can cite its evidence through a separate record. `links_concept` and `mentions` record explicit links to concepts and textual case references in the running analysis.
- **Interpretation.** `comparison_lens` comes from the case comparison table. `applies` and `interpreted_through` are analytical judgments. Read the matching application or comparison for the question and its limits. An application joins one case, one source and one or more concepts. Do not combine every source in a case with every concept in that case.
- **Revision evidence.** `AR-` entries describe 32 selected historical commits, including concept-only changes. `added_citation` records a registered URL in added lines of the running analysis, including rewritten lines. `created_file` and `edited_file` describe concept notes changed in that commit. They establish repository history. They do not establish intellectual priority or direct influence. `case_focus` is an editorial selection. `analysis_section` locates the current discussion.
- **Independence.** C12 and C31 examine the same incident. Two cases, two documents or two citations can still describe one observation.
- **Keys.** Source IDs are permanent. Cases use C01–C42 and successors. A concept key is the filename stem under `research/concepts/`. Preserve it when revising the title. Section names are navigation labels. If a heading changes, update the associated section field in the historical register.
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
