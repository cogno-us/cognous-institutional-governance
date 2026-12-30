# Delegation and recovery

[Comparison overview](synthesis-review.md) · [All classifications](syntheses.csv) · [Sources](../bibliography/synthesis-literature.md)

Each entry began at S3. A retained S3 identifies the particular diagnostic step worth testing. S2 credits the application of an existing procedure. The test describes a proposed way to challenge the remaining contribution. These exercises have not been run as part of the review.

## [Authority Attribution](../concepts/authority-attribution.md)

**S3 → S2 · Application**

Authenticated delegation, delegation-scoped observation and VERA already address traceable grants and withdrawal of specific authority.

**What remains.** Apply these checks together to the principal, mandate version, expiry and transaction at commitment. The procedure relies on existing authorization and replay methods.

**Test.** Use the same action under a valid grant, a revoked grant and an independent grant. If the ordinary authorization record already distinguishes them, do not claim a new attribution method.

[AS-0141 · Liu, Yu & Jiang · VERA · Authority-Preserving Edge Revocation for Federated AI-Agent Workflows](https://arxiv.org/abs/2608.30091) · [AS-0464 · South et al. · Authenticated Delegation and Authorized AI Agents](https://arxiv.org/abs/2501.09674) · [AS-0474 · Mishra and Sharad · Observability for Delegated Execution in Agentic AI Systems (preprint)](https://arxiv.org/abs/2606.09692)

## [Authority recoverability](../concepts/authority-recoverability.md)

**S3 → S3 · Operationalization**

Delegation, selective revocation and execution stops have explicit precedents. Successful stopping does not demonstrate restoration of direction.

**What remains.** Require a legitimate successor to issue a contrary objective. Verify which rule governs pending and downstream commitments while service continues.

**Test.** Compare stop-only and successor exercises. If all new work stops but the replacement decision cannot take effect, record containment separately from recovered authority.

[AS-0120 · Tomašev et al. (2026) · Intelligent AI Delegation](https://arxiv.org/abs/2602.11865) · [AS-0141 · Liu, Yu & Jiang · VERA · Authority-Preserving Edge Revocation for Federated AI-Agent Workflows](https://arxiv.org/abs/2608.30091) · [AS-0142 · Sajjad Khan · Stop Means Stop · Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives](https://arxiv.org/abs/2607.14166)

## [Autonomy Expansion Evidence](../concepts/autonomy-expansion-evidence.md)

**S3 → S3 · Operationalization**

Permission frameworks distinguish authorized autonomy from capability. Existing evaluations test multiple scopes and safeguards before deployment.

**What remains.** Test the incremental set of reachable outcomes against new affected parties and expiry of each remedy. Include restoration of the old grant.

**Test.** Keep the model fixed and expand one permission. Show a newly reachable consequence that the prior assessment missed. If nothing changes, the claimed expansion needs rechecking.

[AS-0418 · OpenAI · Managing Frontier AI Risk from Training to Deployment](https://openai.com/index/managing-frontier-ai-risk/) · [AS-0441 · Xabier Muruaga · Bounded Agents — Delegation Security for Multi-Agent AI Systems (preprint)](https://arxiv.org/abs/2608.15888) · [AS-0462 · Zheng et al. · Separating Capability from Permission (preprint)](https://arxiv.org/abs/2607.23438) · [AS-0475 · Luo et al. · Evaluating Permission Control in LLM Agents (preprint)](https://arxiv.org/abs/2612.08592)

## [Collective failure under local compliance](../concepts/collective-failure-under-local-compliance.md)

**S3 → S3 · Operationalization**

Non-compositional safety and trajectory assurance already explain why separate checks can miss shared violations.

**What remains.** Reconstruct each participant’s actual authority at commitment, classify uncertain compliance separately and replay changed timing under a preset collective obligation.

**Test.** If any necessary act violated its own rule, classify a local breach. If outcomes persist without interaction, test whether the shared constraint was specified incorrectly.

[AS-0376 · Risks and Controls for Multi-Agent Systems — A Framework for Deployment Across Organisational Boundaries (arXiv 2608.26626)](https://arxiv.org/abs/2608.26626) · [AS-0442 · Cosimo Spera · Safety Is Non-Compositional — A Formal Framework for Capability-Based AI Systems (preprint)](https://arxiv.org/abs/2603.15973) · [AS-0460 · Lotfi et al. · Securing Agentic AI — From Per-Action Checks to Trajectory Assurance (preprint)](https://arxiv.org/abs/2608.01558)

## [Control Retention Horizon](../concepts/control-retention-horizon.md)

**S3 → S3 · Operationalization**

Open-weight release analyses already explain why downstream copies can defeat provider recall.

**What remains.** Estimate the latest demonstrated intervention point for each actor, control and distribution route. Distinguish transfer to a recipient from loss across all actors.

**Test.** Attempt the same authorized intervention at successive delays. Report a lower bound if every trial succeeds. Untested copies remain unknown.

[AS-0037 · International AI Safety Report 2026](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026) · [AS-0419 · UC Berkeley · Response to NTIA on AI openness and model weights (2024), section on regaining control](https://cltc.berkeley.edu/wp-content/uploads/2024/04/NTIA-2024-AI-Openness-RFC-Berkeley-Response.pdf)

## [Control-plane independence](../concepts/control-plane-independence.md)

**S3 → S3 · Operationalization**

Independent assessment, adequate access and separate stopping functions are established controls.

**What remains.** Remove the operating team in rehearsal. Test preservation, suspension, independent confirmation and reversal of an erroneous stop separately, including shared administrators.

**Test.** Disable the normal reporting path and retry. Distinguish inability to stop from inability to prove that a stop worked.

[AS-0142 · Sajjad Khan · Stop Means Stop · Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives](https://arxiv.org/abs/2607.14166) · [AS-0359 · Casper et al. · Black-Box Access Is Insufficient for Rigorous AI Audits (2024)](https://arxiv.org/abs/2401.14446) · [AS-0428 · NIST · SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

## [Observability as a condition of delegation](../concepts/observability-as-a-condition-of-delegation.md)

**S3 → S3 · Operationalization**

Ongoing usage controls already make authorization conditional. Delegation-specific observation and selective revocation address attribution and unrelated grants.

**What remains.** Remove a required record rather than the grant itself. Check scoped suspension, treatment of queued actions and reconstruction of the observation gap before resumption.

**Test.** Restore a live feed with historical gaps. If the action resumes despite missing evidence essential to that grant, current visibility is being mistaken for continuous coverage.

[AS-0141 · Liu, Yu & Jiang · VERA · Authority-Preserving Edge Revocation for Federated AI-Agent Workflows](https://arxiv.org/abs/2608.30091) · [AS-0435 · Park and Sandhu · The UCON ABC Usage Control Model (2004)](https://people.cs.vt.edu/~kafura/cs6204/Readings/RBAC/SanduNextGenerationAccessControlFullPaper.pdf) · [AS-0474 · Mishra and Sharad · Observability for Delegated Execution in Agentic AI Systems (preprint)](https://arxiv.org/abs/2606.09692)

## [Revocation propagation](../concepts/revocation-propagation.md)

**S3 → S3 · Operationalization**

VERA tests selective withdrawal while preserving independently supported authority. Fujimura addresses cross-application withdrawal. Zanzibar addresses consistent authorization.

**What remains.** Extend the check to behavioral persistence in saved templates, dormant queues and new handoffs after restart. A current permission record can coexist with obsolete instructions.

**Test.** Replay both a withdrawn and a still-valid restriction after restart. If old behavior returns despite correct grants, trace the surviving copy before blaming authorization.

[AS-0141 · Liu, Yu & Jiang · VERA · Authority-Preserving Edge Revocation for Federated AI-Agent Workflows](https://arxiv.org/abs/2608.30091) · [AS-0417 · Ko Fujimura · Grant Once, Revoke Everywhere — Cross-Application AI Agent Authorization via On-Chain Credentials (preprint)](https://arxiv.org/abs/2612.44375) · [AS-0448 · Pang et al. · Zanzibar — Google’s Consistent, Global Authorization System (2019)](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

## [Termination Propagation](../concepts/termination-propagation.md)

**S3 → S3 · Operationalization**

Khan directly tests cancellation orphans, replay and effects after timeouts. Revocation and trajectory assurance address downstream obligations.

**What remains.** Extend observation beyond the framework to suppliers and delayed retries. Record the last new external effect separately from earlier effects that still require repair.

**Test.** Use independent timestamps for commitment and delivery. Late arrival of an already committed result is not proof of a new post-stop action. Mark unobserved branches unknown.

[AS-0141 · Liu, Yu & Jiang · VERA · Authority-Preserving Edge Revocation for Federated AI-Agent Workflows](https://arxiv.org/abs/2608.30091) · [AS-0142 · Sajjad Khan · Stop Means Stop · Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives](https://arxiv.org/abs/2607.14166) · [AS-0460 · Lotfi et al. · Securing Agentic AI — From Per-Action Checks to Trajectory Assurance (preprint)](https://arxiv.org/abs/2608.01558)
