# Control and recovery

[Comparison overview](synthesis-review.md) · [All classifications](syntheses.csv) · [Sources](../bibliography/synthesis-literature.md)

S1 restates a principle. S2 applies it to a decision. S3 identifies a diagnostic step already present in the entry beyond the nearest precedents examined. The test describes a proposed way to challenge the remaining contribution. These exercises have not been run as part of the review.

## [Governability by Architectural Selection](../concepts/governability-by-architectural-selection.md)

**S2 → S3 · Operationalization**

Anthropic discusses tradeoffs between workflows and agents. Kim and colleagues compare architectures with standardized tool and token budgets. The controllability survey examines alternative supervision designs.

**What remains.** The existing comparison holds reviewer staffing fixed across architectures and measures interruption and recovery alongside benefit. Equal compute can conceal unequal demands on the people who must regain control.

**Test.** Replay matched cases with the same staff and a common stop instruction. Measure missed errors, time to stop and restoration work. If workload and recovery match, the added criteria do not change selection.

[AS-0033 · Kim et al. · Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) · [AS-0491 · Anthropic · Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) · [AS-0531 · On Controllability in Agentic AI — A Survey](https://link.springer.com/article/10.1007/s11023-026-09783-y)

## [Governance oscillation](../concepts/oscillation.md)

**S2 → S2 · Application**

Sterman explains how delays impede learning from feedback. Adaptive policy pathways relate signals to policy changes under uncertainty.

**What remains.** The entry uses control histories to distinguish a pendulum, an enduring restriction and a response to new risk. Review dates and separate thresholds apply established feedback controls.

**Test.** Compare matched risk periods with and without separate tightening and relaxation triggers. If reversals follow independent changes in risk, avoid diagnosing instability from reversals alone.

[AS-0430 · Haasnoot et al. · Dynamic Adaptive Policy Pathways, in Decision Making under Deep Uncertainty](https://link.springer.com/chapter/10.1007/978-3-030-05252-2_4) · [AS-0493 · Sterman · Learning in and about complex systems](https://rss.onlinelibrary.wiley.com/doi/full/10.1002/sdr.4260100214)

## [Permission Interaction Risk](../concepts/permission-interaction-risk.md)

**S2 → S2 · Application**

Kuhn analyzes mutually exclusive roles. NIST describes testing separation of duties. Luo and colleagues apply permission analysis to agents.

**What remains.** The entry extends established combination testing to delegated tools and the final outcome. Individual permission checks can overlook the ability to complete both steps of a transaction.

**Test.** Compare each grant alone and together on a simulated transaction. If the combined holder still requires an independent approver, the alleged route to unilateral completion fails.

[AS-0475 · Luo et al. · Evaluating Permission Control in LLM Agents (preprint)](https://arxiv.org/abs/2612.08592) · [AS-0496 · NIST SP 800-192 · Verification and Test Methods for Access Control Policies/Models](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-192.pdf) · [AS-0514 · Kuhn · Mutual Exclusion of Roles as a Means of Implementing Separation of Duty in Role-Based Access Control Systems](https://www.nist.gov/publications/mutual-exclusion-roles-means-implementing-separation-duty-role-based-access-control)

## [Selective coupling](../concepts/coupling.md)

**S2 → S2 · Application**

AWS recommends loose coupling. Multi-agent risk guidance addresses coordination across organizational boundaries. Basel resilience guidance covers dependencies and disruption testing.

**What remains.** The entry applies isolation exercises to evidence, authority and shared reviewers as well as software. It does not supply a rule for the optimal amount of coupling.

**Test.** Disable a shared resource in rehearsal. Check both recovery independence and missed handoffs. If separation prevents a common failure while blocking timely coordination, report both effects.

[AS-0311 · Basel Committee on Banking Supervision · Operational resilience (ORR 20)](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/orr/20) · [AS-0376 · Risks and Controls for Multi-Agent Systems — A Framework for Deployment Across Organisational Boundaries (arXiv 2608.26626)](https://arxiv.org/abs/2608.26626) · [AS-0499 · AWS · REL04-BP02 Implement loosely coupled dependencies - Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_loosely_coupled_system.html)

## [Structural correction](../concepts/structural-correction.md)

**S2 → S2 · Application**

The review of double-loop learning credits Argyris and Schön with questioning governing assumptions. GAO examines correction of audit findings. OHCHR addresses individual remedy.

**What remains.** Separating benefit restoration, mechanism repair and revision of an objective assigns distinct responsibilities in automated decisions. The underlying levels of learning are established.

**Test.** Track comparable eligible cases after repair, including people who never appealed. If recurrence shifts to another group, avoid declaring the mechanism corrected.

[AS-0330 · US GAO · Single Audit, Actions Needed to Ensure That Findings Are Corrected (GAO-02-705)](https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-02-705/html/GAOREPORTS-GAO-02-705.htm) · [AS-0332 · Auqui-Caceres and Furlan · Revitalizing Double-Loop Learning in Organizational Contexts (2023), review of Argyris and Schön](https://onlinelibrary.wiley.com/doi/full/10.1111/emre.12615) · [AS-0459 · OHCHR · Access to Remedy in Cases of Business-Related Human Rights Abuse (2024)](https://digitallibrary.un.org/record/4068913/files/HR_PUB_24_1-EN.pdf)
