# Termination Propagation

Application of [Intervention Compellability](intervention-compellability.md) · [Test G4.2](../instruments/G4.md)

Confirm that dependent tasks stop or reach an authorized safe state.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

A stop takes effect across a delegated workflow only when all activities within its scope cease or enter an authorized safe state. A parent can stop while a queued task still runs.

Map training jobs, internal agents, hosted instances and independently distributed copies. Distinguish activities that failed to stop from those the issuing party never controlled.

An active retry after a stop points to incomplete propagation. A transfer posted before the stop may still require reversal even after all processes have halted.

## Practical check

Issue a controlled stop at different stages. Observe workers, queues, retries and supplier requests independently. Record the last new effect and separate it from earlier effects still needing repair.

[Related practice — Financial Stability Board, October 2026, PDF page 59](https://www.fsb.org/uploads/P151026-1.pdf#page=59)

[Withdrawal latency](withdrawal.md) · [Control Retention Horizon](control-retention-horizon.md) · [Environmental persistence of agency](environmental-persistence-of-agency.md) · [Concept index](README.md)

</details>
