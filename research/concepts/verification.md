# Verification bottleneck

Application of [Governability Gradient](gradient.md)

Compare sustainable throughput across production, verification, authorization and execution.

<details><summary>Evidence, examples and limits</summary>

<!-- application evidence -->

In a serial workflow, sustainable throughput cannot exceed the smallest comparable capacity for production, verification, authorization or execution. Parallelism, rework and changing quality thresholds complicate the estimate.

## Weak-link divergence

The slowest step in producing a result may differ from the slowest step in correcting it. A laboratory may wait for experiments while its reviewers wait for independent evidence. Shortening experiments could enlarge the review queue. Map both paths and check whether relieving one constraint changes the other.

## Practical check

Hold acceptance standards fixed and trace actual queues. For a software migration, separate time spent checking code from time spent waiting, redesigning or deploying it. If checks scale cheaply the constraint may move elsewhere.

[Verification migration](migration.md) · [Levels of correctness](correctness.md) · [Corrective information bottleneck](corrective-information-bottleneck.md) · [Asymmetric recursive development](asymmetric-recursive-development.md) · [Concept index](README.md)

</details>
