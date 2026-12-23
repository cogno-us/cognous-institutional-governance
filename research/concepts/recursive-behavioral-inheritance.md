# Recursive behavioral inheritance

When one generation produces examples used to train its successor, ways of acting can persist across generations. A useful correction and an unnoticed shortcut can travel through the same process. Repeated transmission can occur even if overall performance stays flat.

[Anthropic describes](https://alignment.anthropic.com/training/interventions/) filtering earlier models’ transcripts before reusing them. A correct final answer may survive selection even when the method would fail on an unfamiliar task. Similar conduct in two generations could also arise from shared tasks or incentives.

## Practical check

In a controlled comparison, vary only the inclusion of a known set of predecessor examples. Measure the targeted behavior on unfamiliar tasks with independently checked outcomes. Repeat with corrected examples and trace whether the effect survives a further generation. If behavior persists without those examples, investigate shared rewards and other sources.

[Recursive improvement](recursion.md) · [Derivative knowledge governability](derivative-knowledge-governability.md) · [Evidence custody](custody.md) · [Concept index](README.md)
