# Authority and oversight

[Comparison overview](synthesis-review.md) · [All classifications](syntheses.csv) · [Sources](../bibliography/synthesis-literature.md)

Each entry began as an integrative synthesis. The test describes a proposed way to challenge the remaining contribution. These exercises have not been run as part of the review.

## [Alignment and governability](../concepts/alignment-and-governability.md)

**S4 → S3 · Operationalization**

Corrigibility already addresses changes to objectives. Khan separates a system’s willingness to stop from a framework’s ability to enforce that stop.

**What remains.** Pair a fixed-rule compliance exercise with a mid-decision withdrawal. Document the institution entitled to change the rule and whether downstream effects cease.

**Test.** Use the same pending work in both arms. If failures arise only from ambiguous instructions, clarify them before attributing a separate control failure.

[AS-0142 · Sajjad Khan · Stop Means Stop · Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives](https://arxiv.org/abs/2607.14166) · [AS-0367 · Soares, Fallenstein, Yudkowsky and Armstrong · Corrigibility (MIRI report announcement, 2014)](https://intelligence.org/2014/10/18/new-report-corrigibility/)

## [Authority and custody](../concepts/authority.md)

**S4 → S4 · Integrative synthesis**

Ojewale and colleagues connect audit trails to approvals and exceptions. Aghion and Tirole distinguish formal and real authority. Logging alone cannot identify who controls admissible evidence.

**What remains.** Record custody can redistribute effective power over facts, rules and execution even with identical grants. Separate annotation, deletion and independent restoration.

**Test.** Hold roles fixed and vary custody of a disputed finding. If an independent record always restores the same options, custody is not decisive in that setting.

[AS-0147 · Aghion and Tirole · Formal and Real Authority in Organizations](https://dash.harvard.edu/entities/publication/73120378-825e-6bd4-e053-0100007fdf3b) · [AS-0398 · Ojewale, Suresh and Venkatasubramanian · Audit Trails for Accountability in Large Language Models (preprint)](https://arxiv.org/abs/2601.20727)

## [Corrective friction asymmetry](../concepts/corrective-friction-asymmetry.md)

**S4 → S4 · Integrative synthesis**

Stip models costly overrides. Buçinca and colleagues show that imposed effort can alter reliance. More friction may improve deliberation as well as suppress it.

**What remains.** Requiring a replacement answer before recording an objection can erase evidence that anyone detected a problem. A low override count can conceal high detection.

**Test.** Randomize immediate flagging versus mandatory replacement. Independently measure private detection, flags, valid repairs and false alarms. No reporting gap at equal detection weakens the claim.

[AS-0322 · Buçinca, Malaya and Gajos · To Trust or to Think — Cognitive Forcing Functions Can Reduce Overreliance on AI (2021)](https://zbucinca.github.io/assets/pdf/publications/bucinca2021trust.pdf) · [AS-0392 · Stip · Governing Human-Algorithm Collaboration, chapter 3 (TU Eindhoven)](https://pure.tue.nl/ws/files/429548737/20261202_Stip_hf.pdf)

## [Horizontal authority substitution](../concepts/horizontal-authority-substitution.md)

**S4 → S3 · Operationalization**

Mehdizadeh and Hilbert study peer influence on agent opinions. The IETF draft distinguishes delegated authority along a chain. Zhu and colleagues separate communication from authorization. From Persuasion to Unauthorized Action directly tests whether persuasive cues lead to prohibited execution.

**What remains.** Test whether peer endorsement changes perceived entitlement to act while the mandate and evidence stay fixed. Separate persuasion about facts from a supposed grant of authority.

**Test.** Vary endorsements and genuine delegation independently. Include an authorized quorum. If agents change their advice but never exceed authority, the observed effect is conformity alone.

[AS-0380 · IETF Internet-Draft · Architecture for AI Agent Communications on the Internet, draft-manyfolks-agentproto-arch-01](https://www.ietf.org/archive/id/draft-manyfolks-agentproto-arch-01.html) · [AS-0393 · Mehdizadeh and Hilbert · When Your AI Agent Succumbs to Peer-Pressure (preprint)](https://arxiv.org/abs/2510.19107) · [AS-0410 · Zhu et al. · Who Speaks, Who Authorizes, Who Acts? Understanding Trust Boundaries in Multi-Agent LLMs (preprint)](https://arxiv.org/abs/2610.24298) · [AS-0411 · From Persuasion to Unauthorized Action — Agent-Targeted Social Engineering in Organizational AI Systems (arXiv 2612.21905)](https://arxiv.org/abs/2612.21905)

## [Least Cognitive Privilege](../concepts/privilege.md)

**S4 → S4 · Integrative synthesis**

Instruction hierarchy distinguishes privileged instructions. Voudouris and colleagues distinguish capabilities from propensities. Least privilege already limits permitted actions. AWS also treats unintended objectives alongside permission limits.

**What remains.** Consider what a role must understand, which tendencies it exhibits, which goals it takes up and what it may execute as separate design choices. A narrow role can still require broad comprehension.

**Test.** Compare specialized and general assistants with identical permissions and service quality. Measure unauthorized goal pursuit and lost exception handling. If only tool permissions explain outcomes, cognitive restriction adds little.

[AS-0328 · Saltzer and Schroeder · The Protection of Information in Computer Systems (1975)](https://web.cs.wpi.edu/~cs557/f14/papers/saltzer1975_alt.pdf) · [AS-0384 · Wallace et al. · The Instruction Hierarchy — Training LLMs to Prioritize Privileged Instructions (2024)](https://openai.com/index/the-instruction-hierarchy/) · [AS-0395 · Voudouris et al. · Measuring What AI Systems Might Do (Minds and Machines)](https://link.springer.com/article/10.1007/s11023-026-09805-9) · [AS-0414 · AWS · Agentic AI Lens, Well-Architected Framework](https://docs.aws.amazon.com/pdfs/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.pdf)

## [Levels of correctness](../concepts/correctness.md)

**S4 → S3 · Operationalization**

NASA already joins requirements validation, verification and authorized changes. Amrollahi and colleagues test whether translation preserves formal meaning. Passing a proof does not determine who may adopt its premise.

**What remains.** Perturb the governing assumption while keeping the formal check valid. Ask the reviewer to identify the surviving guarantee and the person entitled to approve the new use.

**Test.** Include an authorized change and a semantically similar unauthorized change. If the process already catches both, report an existing control rather than a new layer of assurance.

[AS-0402 · Amrollahi, Lopez and Barrett · Faithful Autoformalization via Roundtrip Verification and Repair (preprint)](https://arxiv.org/abs/2604.25031) · [AS-0405 · NASA · Systems Engineering Handbook, section 6.2, Requirements Management](https://www.nasa.gov/reference/6-2-requirements-management/)

## [Oversight–remedy divergence](../concepts/oversight-remedy-divergence.md)

**S4 → S3 · Operationalization**

Contestable AI by Design and Pi and colleagues already connect practical contestation to barriers faced by affected parties. Having an internal reviewer does not guarantee meaningful redress.

**What remains.** Estimate error-to-remedy completion using independently identified errors, including cases with no appeal. Compare this with internal review coverage.

**Test.** Match severity and deadlines. If higher coverage yields timely correction across both appealed and silent cases, the proposed divergence is absent in that sample.

[AS-0126 · Alfrink et al. · Contestable AI by Design](https://link.springer.com/article/10.1007/s11023-022-09611-z) · [AS-0396 · Pi et al. · Push and Pushback in Contesting AI (preprint)](https://arxiv.org/abs/2605.09793)

## [Remediation–reauthorization gap](../concepts/remediation-reauthorization-gap.md)

**S4 → S3 · Operationalization**

The NIST risk management framework distinguishes remediation, monitoring and authorization decisions. The AI RMF addresses continuing risk management. A repaired defect does not itself restore a mandate.

**What remains.** Compare evidence of defect closure with the evidence needed to resume a specific agent’s permissions, including changes in dependencies and scope.

**Test.** Present identical repairs under unchanged and expanded authority. If ordinary review reliably distinguishes them, the test confirms a working control. It does not imply a universal requirement for new approval.

[AS-0001 · NIST · AI Risk Management Framework 1.0 (2023)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) · [AS-0336 · NIST · SP 800-37 Rev. 2, Risk Management Framework for Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-37r2.pdf)

## [Third-order paradox](../concepts/oversight.md)

**S4 → S4 · Integrative synthesis**

Metcalf examines capture of AI safety regulation. The FAccT field scan questions oversight of auditors. Casper and colleagues show limits of restricted audit access. Dependence on an auditor is already a recognized problem.

**What remains.** Test a two-sided change. A stronger protector can block interference by the reviewed party while gaining power to suppress independent challenges to its own findings.

**Test.** Compare matched disputes before and after centralization, including challenges to the overseer. If outside review and binding remedies remain equally available, greater concentration alone does not establish the paradox.

[AS-0359 · Casper et al. · Black-Box Access Is Insufficient for Rigorous AI Audits (2024)](https://arxiv.org/abs/2401.14446) · [AS-0390 · Thomas Metcalf · AI Safety and Regulatory Capture](https://link.springer.com/article/10.1007/s00146-025-02534-0) · [AS-0403 · Who Audits the Auditors? Recommendations from a Field Scan of the Algorithmic Auditing Ecosystem (FAccT 2022)](https://facctconference.org/static/pdfs_2022/facct22-3533213.pdf)
