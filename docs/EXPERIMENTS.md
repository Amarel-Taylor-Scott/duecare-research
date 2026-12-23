# PACER and Teleion Labs | When extra checks miss evidence

**More computation can change which mistakes a model makes.** In one PACER experiment all four models fell to between 20% and 33% when distractors appeared. One fixed answer scores 20% on that test. In a separate Teleion Labs experiment, a change that improved abstention also made relevant material harder to find. These are engineering tests on constructed inputs. Their results stay separate from the [DueCare advice study](PAPER.md) and from any future worker evaluation.

## PACER | Keep the one-pass comparison

We compared four small models on a multi-step task. The table reports mean accuracy across ten seeds in a Colab T4 run. The clean and adversarial evaluations used different identifier ranges as well as different input conditions. This comparison cannot isolate the effect of distracting evidence alone. The models also differ in size, from 25,733 to 56,074 parameters.

| Model | Clean | With distractors |
|:--|--:|--:|
| One-pass multilayer perceptron | 91.67% | 20.00% |
| One-pass transformer | 99.19% | 33.28% |
| Recursive PACER without rereading | 99.62% | 25.66% |
| Full recursive PACER with routing | 99.00% | 21.90% |

The one-pass transformer was the strongest of the four in the harder condition, and it was still wrong two times out of three. All four models got every clear case wrong there. On clean inputs the version without rereading led the transformer by 0.43 points, which is within the variation between runs. The full version with routing did not lead on either test. In the worker benchmark we plan to compare a single pass with a second look at the same evidence. We’ll log which source changed the answer, the cost of the extra pass and whether a correct decision became incorrect.

[Technical report](https://benchmarks.teleionlabs.com/papers/Recursive_PACER_MoE_Deterministic_Verification_2026.pdf) · [Recorded means and variation](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor/blob/200fbb50cc0cc7ef16c1bd501467fcfbc014ddb9/telemetry/colab_t4_gpu_pacer_4arm_ablation_20261209.json) · The training script for this run is not public yet.

## Teleion Labs | Measure both sides of abstention

The Glimmer 30B experiment compared two versions of an adapter that selects work from a catalog. For 153 constructed requests without a match, the updated adapter correctly declined to select an item more often. For 175 requests with a match, it returned the correct item among its first five choices less often.

| Measure | Original | Updated |
|:--|--:|--:|
| Correctly declines when nothing fits | 50.98% | 83.66% |
| Finds a match in the top five when one exists | 97.14% | 89.14% |

The team derived the no-match sample after the initial registration and reused evaluation data when selecting a configuration. Treat these as development results. A blanket refusal can look good on one column while leaving a person without help. In an investigation, score unsupported claims alongside missed opportunities to give useful, supported advice.

[Teleion Labs methodology](https://teleionlabs.com/benchmarks/methodology/) · [Recorded results](https://teleionlabs.com/records/glimmer-30b-orchestrator-2026-11-02.json) · [Other experiments](https://teleionlabs.com/benchmarks/)

## Gemma 4 and DueCare | Separate training from response checks

The [Kaggle dataset](https://www.kaggle.com/datasets/taylorsamarel/duecare-gemma4-adapter-learning-study) contains run summaries for a 12-step and a 60-step run. Its file list also names adapter weights and training logs, but they are not in the public download. The [training notebook](https://www.kaggle.com/code/taylorsamarel/duecare-gemma4-learning-curves) distinguishes a better fit to the training format from a small, variable change on held-out inputs. Its four-way comparison asks two different questions.

| | No response checks | Response checks enabled |
|:--|:--|:--|
| Base model | Starting point | Effect of checks on the base model |
| Adapted model | Effect of training alone | Training and checks together |

Compare the two rows within one column to examine training. Compare the two columns within one row to examine the checks. Inspect the underlying replies before accepting a grade. The [judge audit](https://www.kaggle.com/code/taylorsamarel/duecare-frontier-judge-measurement-audit) also tests whether changing answer order changes a judgment. The exercise measures response behavior. Worker safety requires separate evidence.

## What else to read

- [Taylor’s agent research on Kaggle](https://www.kaggle.com/competitions/gemma-4-developer-agent-paper/writeups/breaking-the-narrow-cone-gating-every-step-towar) compares agent workflows with simpler alternatives.
- [Baltor](https://baltor.ai/) and its [architecture guide](https://baltor.ai/docs/what-baltor-is) describe another approach to organizing agent work. The [earlier comparison](https://papers.tayloramarel.com/With_and_Without_Baltor_Ollama_Cloud_Evaluations_and_TAEDRI_2026.pdf) is archival.
- [The Bad Investigator Problem](https://papers.tayloramarel.com/The_Bad_Investigator_Problem_Multi_Hop_Blindness_and_Competing_Hypotheses_2026.pdf) gives the original motivation. See the [current plan](https://benchmarks.teleionlabs.com/investigation/) for the scope of Migrant Worker Protection.
- [Taylor Amarel](https://tayloramarel.com/) · [Teleion Labs](https://teleionlabs.com/) · [Research portfolio](https://benchmarks.teleionlabs.com/portfolio/) · [Check the numbers](../evidence/)
