# Assurance and evidence

[Comparison overview](synthesis-review.md) · [All classifications](syntheses.csv) · [Sources](../bibliography/synthesis-literature.md)

Each entry began at S3. A retained S3 identifies the particular diagnostic step worth testing. S2 credits the application of an existing procedure. The test describes a proposed way to challenge the remaining contribution. These exercises have not been run as part of the review.

## [Assurance Dependency Propagation](../concepts/assurance-dependency-propagation.md)

**S3 → S3 · Operationalization**

Clymer and colleagues organize safety claims around supporting arguments. Jaradat and colleagues trace effects of change on safety evidence. Dynamic AI safety cases also require continuing revision.

**What remains.** Withdraw a finding across organizations and verify timely reconsideration by each dependent decision owner. Exclude decisions with genuinely independent support.

**Test.** Seed an independently supported branch and one with no alternative. Compare recorded dependency flags with decisions actually revisited before commitment.

[AS-0452 · Jaradat, Graydon and Bate · An Approach to Maintaining Safety Case Evidence After a System Change](https://arxiv.org/abs/1404.6846) · [AS-0454 · Clymer et al. · Safety Cases — How to Justify the Safety of Advanced AI Systems](https://arxiv.org/abs/2403.10462) · [AS-0471 · Cârlan et al. · Dynamic Safety Cases for Frontier AI](https://arxiv.org/abs/2412.17618)

## [Assurance Portability](../concepts/assurance-portability.md)

**S3 → S2 · Application**

Reusable safety arguments and dynamic safety cases connect evidence to context. Youssef and colleagues call for repeated local validation. Bok and Sun explicitly test monitor transfer across models and environments.

**What remains.** Vary site and version separately and identify changes in review support. These are applications of established local retesting and evidence reuse methods.

**Test.** Compare selective retesting with full local evaluation. If the checklist misses a change that matters, restrict the transferred claim.

[AS-0416 · A Method to Generate Reusable Safety Case Argument-Fragments from Compositional Safety Analysis (Journal of Systems and Software, 2017)](https://www.sciencedirect.com/science/article/pii/S0164121216301273) · [AS-0471 · Cârlan et al. · Dynamic Safety Cases for Frontier AI](https://arxiv.org/abs/2412.17618) · [AS-0479 · Youssef et al. · All Models Are Local — Time to Replace External Validation with Recurrent Local Validation](https://arxiv.org/abs/2305.03219) · [AS-0482 · Bok and Sun · Monitorability Is Not Portability — Directed Evidence for Runtime Monitor Reuse (preprint)](https://arxiv.org/abs/2612.14846)

## [Correctness Source Problem](../concepts/source.md)

**S3 → S3 · Operationalization**

Legal hallucination and citation benchmarks test false premises and source support. Newman identified the organizational correctness problem.

**What remains.** Cross factual support with institutional applicability. A real but inapplicable rule and a fabricated claim about the correct rule require different diagnoses.

**Test.** Use four combinations of valid scope and accurate content, including a fully valid control. Generic rejection of all doubtful items earns no credit for distinguishing causes.

[AS-0250 · Darlene Newman · Commentary on the Stanford AI Index and organizational correctness (LinkedIn post)](https://www.linkedin.com/posts/darlenenewman_stanford-ai-index-report-2026-ugcPost-7473725839281635329-D_lQ/) · [AS-0421 · Dahl et al. · Large Legal Fictions — Profiling Legal Hallucinations in Large Language Models](https://arxiv.org/abs/2401.01301) · [AS-0472 · When Citations Mislead? A Claim-Level Benchmark for Legal Hallucination Detection (preprint)](https://arxiv.org/abs/2610.10971)

## [Derivative knowledge governability](../concepts/derivative-knowledge-governability.md)

**S3 → S3 · Operationalization**

The Data Provenance Initiative and FAIR principles already trace origin, reuse conditions and licensing.

**What remains.** Use matched copies, paraphrases, combinations and independent discoveries with known histories. Score attribution and permission separately and test later correction before reuse.

**Test.** Include lawful independent material resembling restricted content. A method that blocks it all confuses similarity with dependence. Mark unsettled permissions for adjudication.

[AS-0425 · NIST · FAIR Data Principles, implementation summary](https://www.nist.gov/itl/ssd/information-systems-group/configurable-data-curation-system-cdcs/cdcs-help-and-resources-1) · [AS-0445 · Longpre et al. · The Data Provenance Initiative — A Large Scale Audit of Dataset Licensing and Attribution in AI](https://arxiv.org/abs/2310.16787)

## [Epistemic Capital Durability](../concepts/epistemic-capital-durability.md)

**S3 → S3 · Operationalization**

FAIR reuse principles, data provenance audits and supplier exit planning all test parts of transferability.

**What remains.** After a supplier change, require a successor to reconstruct and revalidate a disputed result. Deduct upkeep and migration effort from work avoided.

**Test.** Compare reuse with rebuilding under the same quality standard. If reconstruction costs more, accessibility alone cannot establish retained economic value.

[AS-0333 · Basel Committee on Banking Supervision · Third-party risks (ORR 30), exit planning and testing](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/orr/30) · [AS-0425 · NIST · FAIR Data Principles, implementation summary](https://www.nist.gov/itl/ssd/information-systems-group/configurable-data-curation-system-cdcs/cdcs-help-and-resources-1) · [AS-0445 · Longpre et al. · The Data Provenance Initiative — A Large Scale Audit of Dataset Licensing and Attribution in AI](https://arxiv.org/abs/2310.16787)

## [Epistemic readiness](../concepts/epistemic-readiness.md)

**S3 → S2 · Application**

Government data quality guidance traces errors to source and considers the location of correction. FAIR principles support provenance.

**What remains.** Apply these practices to identifying the person who can amend a contested record and reopen a decision. A worked trace alone supplies no readiness threshold.

**Test.** Give staff a documented error and record whether they can change the decision. A successful demonstration on one record cannot certify the whole institution.

[AS-0425 · NIST · FAIR Data Principles, implementation summary](https://www.nist.gov/itl/ssd/information-systems-group/configurable-data-curation-system-cdcs/cdcs-help-and-resources-1) · [AS-0453 · UK Government · The Government Data Quality Framework, guidance on fixing quality issues at source](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance)

## [Evidence custody](../concepts/custody.md)

**S3 → S2 · Application**

NIST audit controls cover record protection and retention. AI audit trails link events to governance records.

**What remains.** Apply those controls to a reconstruction after staff turnover, retaining disagreement and lawful deletion constraints. The core records procedure is established.

**Test.** Use a disputed record with an authorized amendment. Reviewers should distinguish original content, correction and permitted deletion without retaining unnecessary personal information.

[AS-0398 · Ojewale, Suresh and Venkatasubramanian · Audit Trails for Accountability in Large Language Models (preprint)](https://arxiv.org/abs/2601.20727) · [AS-0428 · NIST · SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

## [Oversight evidence integrity](../concepts/oversight-evidence-integrity.md)

**S3 → S3 · Operationalization**

Process mining catalogs event-log imperfections. Theodoro addresses actions missing even from intact logs. A tamper-evident record can be incomplete.

**What remains.** Mix an omitted event, a delay and a valid reversal. Require independent reviewers to withhold only conclusions affected by the gap and preserve justified ones.

**Test.** Use an external event register as ground truth. A reviewer who rejects every conclusion has not demonstrated selective judgment.

[AS-0398 · Ojewale, Suresh and Venkatasubramanian · Audit Trails for Accountability in Large Language Models (preprint)](https://arxiv.org/abs/2601.20727) · [AS-0436 · Event Log Imperfection Patterns for Process Mining (Information Systems, 2026)](https://www.sciencedirect.com/science/article/pii/S0306437925001310) · [AS-0461 · Caio Theodoro · Estimating the Agent Actions That No Log Recorded (preprint)](https://arxiv.org/abs/2611.41784)

## [Semantic Coverage Adequacy](../concepts/semantic-coverage-adequacy.md)

**S3 → S3 · Operationalization**

CheckList and contrast sets already probe minimal changes. Dynamic benchmarking actively searches for blind spots.

**What remains.** Track each decisive contrast at three points, from source coverage to representation to behavior. Include cases defined by people affected by errors.

**Test.** Restore a missing distinction at one stage at a time. Do not infer a training-data omission from a failed output when source access is unavailable.

[AS-0426 · Dynabench · Dynamic data collection and benchmarking](https://dynabench.org/about) · [AS-0455 · Ribeiro et al. · Beyond Accuracy — Behavioral Testing of NLP Models with CheckList (ACL 2020)](https://aclanthology.org/2020.acl-main.442.pdf) · [AS-0456 · Gardner et al. · Evaluating Models’ Local Decision Boundaries via Contrast Sets (2020)](https://aclanthology.org/2020.findings-emnlp.117/)
