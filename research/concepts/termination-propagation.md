# Termination Propagation

A stop takes effect across a delegated workflow only when all activities within its scope cease or enter an authorized safe state. A parent can stop while a queued task still runs.

## Practical check

Issue a controlled stop at different stages. Observe workers, queues, retries and supplier requests independently. Record the last new effect and separate it from earlier effects still needing repair.

[Related practice — Financial Stability Board, October 2026, PDF page 59](https://www.fsb.org/uploads/P151026-1.pdf#page=59)

[Withdrawal latency](withdrawal.md) · [Concept index](README.md)
