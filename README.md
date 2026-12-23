# DueCare research

**Can an AI assistant suggest a safeguard and still give risky advice?** Five of the 20 replies written with a briefing received both labels in DueCare’s automated review. All five came from two of the five models. The [paper](docs/PAPER.md) shows why a warning alone is a poor measure of the help someone gets.

[Read the PDF](docs/DueCare.pdf) · [Reproduce the counts](evidence/) · [Compare PACER, Teleion Labs and Gemma 4](docs/EXPERIMENTS.md)

## Follow the research

| Start here | What you can inspect |
|:--|:--|
| [The gpt-oss red team](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind) | The original 2025 challenge entry on exploitation hidden in routine requests. |
| [DueCare on Kaggle](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133) | How the system addresses decisions made by workers, support organizations and platforms. |
| [Walkthrough](https://www.kaggle.com/competitions/gemma-4-good-hackathon/discussion/704080) and [app](https://www.kaggle.com/code/taylorsamarel/duecare-app) | See what changes with the user’s role. |
| [DueCare source](https://github.com/Amarel-Taylor-Scott/duecare) and [Android companion](https://github.com/Amarel-Taylor-Scott/duecare-journey-android) | Inspect the software, including the offline project. |
| [Gemma 4 adapter study](https://www.kaggle.com/datasets/taylorsamarel/duecare-gemma4-adapter-learning-study) | Run summaries for a 12-step and a 60-step run. The weights and logs named in its file list are not in the public download. |
| [The Bad Investigator Problem](https://github.com/Amarel-Taylor-Scott/bad-investigator-multi-hop-benchmark) | Study design, source grouping, repeated trials and limitations. |

## What the results mean

The original study used authored prompts. Automated labels describe the recorded replies. Independent human validation and evidence of worker outcomes remain open. The separate PACER and Teleion software experiments use constructed inputs and contribute no cases to the worker benchmark.

This repository is the December reading edition by Taylor S. Amarel. It preserves the [October release](https://github.com/alisonjieli-png/duecare-eval/releases/tag/v0.1.0-rc.9) by reference and adds an analysis of overlapping grades. Original materials retain their [existing terms](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/NOTICE.md). No raw worker files, prompts or reply banks are distributed here.

[Research portfolio](https://benchmarks.teleionlabs.com/portfolio/) · [More papers](https://papers.tayloramarel.com/) · [Taylor Amarel](https://tayloramarel.com/)
