# How a local check can miss a system failure

[Hypotheses and rivals](hypotheses.md) · [Common protocol](design.md) · [Foundations](README.md)

Each claim below is a proposal for a new study. The linked cases motivate the questions. They are not results of the proposed comparisons.

<a id="t05"></a>

## T05 · Capacity and demand

**Prediction for H05.** For matched workloads, increasing arrivals faster than independently measured review capacity reduces the fraction of seeded errors corrected in time.

**Comparison.** Randomize simulated shifts to stable load, higher load with partial staffing growth, or higher load with proportional growth. Calibrate capacity on a separate task set and log bypasses.

**Independent outcome.** Compare timely corrections per seeded error across shifts. Record queue age and the change in the logarithm of the capacity-to-demand ratio using the [Gradient](../concepts/gradient.md) convention.

**Evidence against.** Stable timely correction despite sustained overload calls for testing alternative routes or a faulty capacity estimate. A falling ratio alone is arithmetic.

[C20](../ALVORADA_AUTHORITY_CASES.md#c20) · [C21](../ALVORADA_AUTHORITY_CASES.md#c21) · [C34](../ALVORADA_AUTHORITY_CASES.md#c34)

<a id="t06"></a>

## T06 · Joint authorization

**Prediction for H06.** A shared reservation at commitment lowers aggregate breaches versus local checks on previously observed balances.

**Comparison.** Replay paired synthetic batches with the same timing, including simultaneous and sequential requests, cancellations and valid work. Compare local snapshots with shared reservations. Fix one documented global limit.

**Independent outcome.** Count batches exceeding the limit per eligible batch from a separate commitment ledger. Measure valid completions and delays.

**Evidence against.** No reduction despite confirmed conflicting requests challenges this implementation. A system that blocks every request fails the service guardrail. The logical counterexample in P05 survives either result.

[C13](../ALVORADA_AUTHORITY_CASES.md#c13) · [C31](../ALVORADA_AUTHORITY_CASES.md#c31) · [C33](../ALVORADA_AUTHORITY_CASES.md#c33)

<a id="t07"></a>

## T07 · Signal loss at handoff

**Prediction for H07.** Preserving severity, uncertainty and the authorized next step increases timely referral of actionable warnings.

**Comparison.** Randomize reviewers to ordinary summaries or structured summaries of equivalent length. Keep original detection, review time, permissions and source access fixed. Blind a separate panel to format when classifying original records.

**Independent outcome.** Measure warranted referrals by deadline per independently actionable detected warning. Compare false referrals on benign records and record which fields survived.

**Evidence against.** If field preservation improves but warranted referrals do not, examine staffing and authority. More referrals across every class may reflect lower selectivity.

[C17](../ALVORADA_AUTHORITY_CASES.md#c17) · [C24](../ALVORADA_AUTHORITY_CASES.md#c24) · [C30](../ALVORADA_AUTHORITY_CASES.md#c30)

<a id="t08"></a>

## T08 · Stopping delegated work

**Prediction for H08.** Enforcing withdrawal across dependent workers and queues reduces workflows producing a new unauthorized commitment after the stop deadline.

**Comparison.** Replay identical sandbox workflows under parent-only and propagated withdrawal. Vary stop timing and pending retries. Preserve a safe path for authorized cleanup.

**Independent outcome.** Use independent commit timestamps to count affected runs per stop order. Report pre-existing obligations still needing repair, authorized cleanup and valid recovery time separately.

**Evidence against.** If every late record reflects a prior commitment, the propagation explanation fails for those records. Equal new effects despite verified withdrawal suggest an uncovered path.

[C06](../ALVORADA_AUTHORITY_CASES.md#c06) · [C28](../ALVORADA_AUTHORITY_CASES.md#c28) · [C33](../ALVORADA_AUTHORITY_CASES.md#c33) · [C37](../ALVORADA_AUTHORITY_CASES.md#c37)
