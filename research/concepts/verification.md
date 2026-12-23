# Verification bottleneck

In a serial workflow, sustainable throughput cannot exceed the smallest comparable capacity for production, verification, authorization or execution. Parallelism, rework and changing quality thresholds complicate the estimate.

## Practical check

Hold acceptance standards fixed and trace actual queues. For a software migration, separate time spent checking code from time spent waiting, redesigning or deploying it. If checks scale cheaply the constraint may move elsewhere.

[Verification migration](migration.md) · [Levels of correctness](correctness.md) · [Corrective information bottleneck](corrective-information-bottleneck.md) · [Concept index](README.md)
