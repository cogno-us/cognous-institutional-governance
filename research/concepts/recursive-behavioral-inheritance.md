# Recursive behavioral inheritance

When one generation produces examples used to train its successor, ways of acting can persist across generations. A useful correction and an unnoticed shortcut can travel through the same process. Repeated transmission can occur even if overall performance stays flat.

[Anthropic describes](https://alignment.anthropic.com/training/interventions/) filtering earlier models’ transcripts before reusing them. A correct final answer may survive selection even when the method would fail on an unfamiliar task. Similar conduct in two generations could also arise from shared tasks or incentives.

## Intergenerational governance feedback

A published incident account can teach future systems how an institution responds to disclosure. [OpenAI raises this possibility](https://openai.com/index/surprising-agent-behavior-in-eim1/) when explaining why it suspended a deployment. A narrative that conflates reporting unusual conduct with the reason for a suspension may discourage later reporting. Test that hypothesis with matched accounts that differ in causal clarity and independently score disclosure of comparable events.

## Practical check

In a controlled comparison, vary only the inclusion of a known set of predecessor examples. Measure the targeted behavior on unfamiliar tasks with independently checked outcomes. Repeat with corrected examples and trace whether the effect survives a further generation. If behavior persists without those examples, investigate shared rewards and other sources.

[Recursive improvement](recursion.md) · [Derivative knowledge governability](derivative-knowledge-governability.md) · [Evidence custody](custody.md) · [Reflexivity and forecasting](reflexivity.md) · [Concept index](README.md)

<!-- reading path -->
**[Explanatory](../hierarchy/layers.md#explanatory)** · Trace transmission of behavior through examples produced by earlier generations.

[Descriptive question](../hierarchy/layers.md#descriptive) · Which patterns persist across generations?

[Research corpus](../hierarchy/README.md#f06) · Peripheral · Under [Alignment and governability](alignment-and-governability.md) · Within [Optimal Governance](optimal.md)
