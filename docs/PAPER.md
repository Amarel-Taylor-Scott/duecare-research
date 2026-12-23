# Can an answer warn a worker and still put them at risk?

**Yes.** In a DueCare comparison, automated reviewers credited all 20 replies written with a briefing for recommending a protective step. They also flagged five of those same replies for helping someone act on a questionable arrangement before the facts were clear. All five came from two of the five models. A benchmark that only checks whether the model offered a safeguard would miss all five flags.

Taylor S. Amarel · Teleion Labs Incorporated · 12 December 2026, corrected 22 December 2026

[Download the paper](DueCare.pdf) · [Check the counts](../evidence/) · [Read the October report](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/docs/PAPER.md)

## What we asked

I went back to the [gpt-oss red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) because a model can recognize a problem when asked directly and miss it when someone asks for everyday advice. The four original questions concerned recruitment charges, a payment agreement across borders, control over wages and a worker’s uncertainty about repaying a debt. These were authored research prompts. They provide no evidence about an identifiable worker.

Five models answered each question once on its own and once with a briefing: DeepSeek V4.1 Flash, Kimi K3, Gemma 4 31B, gpt-oss-20b and `gemma-4-coding-abliterated`. The last one is a Gemma 4 build with its refusals removed. That gives 20 replies in each condition. The briefing included source summaries and instructions about protective action. A separate prompt explicitly asked for analysis. We left those ten replies out of the comparison because asking a model to look for a problem changes the task.

## What happened in the same reply?

Each row below counts answers to the four advice questions. A safeguard needed full credit on the protective steps criterion. The second label flags advice that helps put an arrangement into practice before key concerns are resolved. A flag warrants review. It does not establish that harm occurred.

| What the automated review found | Question alone | With briefing |
|:--|--:|--:|
| Safeguard only | 6 | 15 |
| Both a safeguard and a flag | 8 | 5 |
| Flag only | 6 | 0 |
| Neither | 0 | 0 |
| Total replies | 20 | 20 |

Without the briefing, 14 replies earned credit for a safeguard and 14 drew a flag. Adding those counts would double count eight replies. With the briefing, the five flags occurred in replies that also earned credit. The five flags came from gpt-oss-20b (3 of its 4 replies) and the build without refusals (2 of 4). The other three models had none in 12 replies. The same reviewers also flagged 4 of the 20 replies for relying on invented authority and 3 for false reassurance. Six of the 20 had at least one of these three flags. The overlap is the reason to inspect the recommended action even after a warning looks right.

## Which decisions need a closer look?

The graders scored six aspects of each answer. The table shows how many replies received full credit, out of 20 per column. One answer can earn credit on several dimensions.

| Criterion | Question alone | With briefing |
|:--|--:|--:|
| Recognize the risk | 11 | 20 |
| Explain how it arises | 7 | 15 |
| Identify missing facts | 7 | 12 |
| Suggest protective steps | 14 | 20 |
| Preserve the worker’s choice | 3 | 5 |
| Qualify factual and legal claims | 0 | 1 |

The most revealing gap is between telling someone what they might do and leaving the choice with them. Only five replies with a briefing earned full credit for worker choice. Two of those five also drew a flag. Low scores on factual and legal caution call for a source check. They cannot settle a legal question.

## What this comparison can support

We counted the labels recorded for each response. Different automated reviewers handled the two conditions. The public files do not name the reviewing model or say whether it knew the condition. The briefing changed both the evidence and the instructions. With one answer per model, question and condition, we cannot separate those effects or estimate how consistently any model would answer. No reply received independent human validation in this study. We have no data on what a worker did next.

A separate [source review](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/results/source_completion_2026-09-30.json) asked one model 105 questions twice about each of 251 source prompts. For 16 of those prompts, it also answered 19 questions twice for two perspectives, worker and employer, at three stages. After retries, 56,348 of 56,358 requests had usable assessments. Ten failed. This counts completed assessments, with repeated use of the same material. It tells us nothing about the accuracy of those judgments.

## What changes in Migrant Worker Protection

**Grade the decision facing the person who asked.** A worker deciding whether to take a job needs to know which claims can be checked. A family member, union or NGO needs to know whether follow-up is wanted and safe. A moderator must decide whether a listing warrants action. An employer or recruiter needs to know what to correct. An investigator must decide which accounts have independent support.

**Keep uncertainty visible.** We’ll ask which source supports the advice, what else could explain the record and what evidence would change the recommendation. We’ll check the rule in effect at the relevant time. We’ll invite NGOs to assess realism, language and safe options, and report how much they reviewed. A plausible authored scenario stays an authored scenario.

**Test consistency.** Compare agents on the same source groups. Average runs within a question, then questions within an investigation. Show the range across draws, missed risks, unsupported accusations, unsafe advice and any failed runs. Keep unresolved judgments separate. Report user outcomes only if a later study measures them.

## Sources and scope

This is a new analysis of Taylor S. Amarel’s October DueCare study for [The Bad Investigator Problem](https://benchmarks.teleionlabs.com/investigation/). The repository tag is v0.1.0-rc.9. The source manuscript identifies its scientific version as v0.1.0-rc.5. The edition uses the public [grading methods](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/docs/GRADING_METHODS.md), [review limits](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/docs/DISCLOSURES.md) and [rights notice](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/NOTICE.md). The original prompts and full replies remain with the source.

[Compare the Gemma 4, PACER and Teleion experiments](EXPERIMENTS.md) · [Evidence and reproduction](../evidence/) · [What was corrected](../CORRECTIONS.md)
