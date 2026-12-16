# How closely do AI models agree about emotion in tutoring conversations?

Two models can read the same tutoring exchange and give it different emotional labels. In a local check of saved annotations, the two annotation streams labeled `claude_sonnet_analysis` and `gpt4_analysis` chose the same top emotion on **4,993 of 11,592 comparable turns (43.1%)**. Of the 16,986 turns in the file, 5,394 lacked at least one model’s analysis or a required field in the top judgment. How much they agreed depended on what they were asked to judge.

This repository accompanies [*Ensembling Large Language Models to Characterize Affective Dynamics in Student–AI Tutor Dialogues*](https://arxiv.org/abs/2510.13862), by Chenyu Zhang, Sharifa Alghowinem and Cynthia Breazeal, ACII 2025 Late Breaking.

## Research setting

A tutor deciding whether to offer a hint might care about both the direction of a student's reaction and its intensity. A model could consistently recognize a negative turn yet disagree with another model over whether it reflects mild uncertainty or strong frustration. That distinction motivated looking at several signals side by side.

The [study](https://arxiv.org/abs/2510.13862) examines two semesters of PyTutor conversations involving 261 undergraduate learners at three U.S. institutions. Each turn contributes a potential observation. A person can contribute many turns, so the number of turns should never be reported as the number of independent learners.

## What the comparison shows

| Question | Measure | Archived result |
|---|---|---|
| Did the models choose the same emotion? | Exact match | 43.1% |
| How much agreement remained after accounting for chance? | Cohen’s κ | 0.310 |
| Did the models rate turns as pleasant or unpleasant in similar ways? | Pearson r for valence | 0.620 |
| Did the models rate the intensity of activation in similar ways? | Pearson r for arousal | 0.192 |

The two models tracked changes in valence more closely than changes in arousal. A single number for overall agreement would hide that difference. These scores compare model judgments. Establishing how students actually felt would require independent evidence.

[Archived results](acii-2025/pytutor_chat_messages_with_llm_analysis.affect_agreement_summary.tsv) · [Selection and scoring code](acii-2025/affect_agreement.py)

## What the project contributes

The [fusion pipeline](acii-2025/fuse_ensemble.py) combines ranked annotations from three model families, Claude, GPT and Gemini. For each turn, it gives higher-ranked judgments more weight within each model, then averages the available model scores. For emotion labels, each model gets one vote per label appearing in its list. The [temporal analysis](acii-2025/temporal_affect_analysis.py) follows the resulting estimates across turns in a session.

The table above compares two individual models. To assess whether adding the third model improves accuracy, the next experiment would compare each model and the ensemble against the same independent annotations.

## Reproduce the fusion check

Run this from the repository root with Python 3.9 or newer. The [checker](acii-2025/check_fusion.py) reads the saved annotations without calling a model or writing to the archive.

```sh
python3 acii-2025/check_fusion.py
```

In the local replay, all **16,986** aligned turns matched on valence, arousal and learning within absolute or relative tolerance of `1e-9`. Two emotion labels differed at rows 2,674 and 9,169, counting from 1. The checker therefore returned exit code 1. The cause remains unresolved. The public dialogue text is masked, so the replay can check the calculation but cannot independently reconstruct the original ratings.

## Where the denominators come from

The two-model table uses the first ranked judgment for each model. Of 16,986 source turns, 4,122 lacked at least one analysis. Another 1,272 lacked a required field in one of the two top judgments. That leaves **11,592** eligible pairs. Counting the matches against all source turns would treat missing annotations as disagreements.

The fusion check instead walks every row of the saved three-model input and output in file order. It checks alignment by role, timestamp and user identifier before comparing the results. Numeric values use rank weights within each model. For example, three complete judgments receive weights of 3/6, 2/6 and 1/6. Emotion labels use presence within each model's list, so repeated mentions by one model cannot give a label extra votes.

The first place to investigate the two replay differences is the [label selection logic](acii-2025/fuse_ensemble.py). It breaks ties using mean valence and then alphabetical order. A row-level investigation should compare eligible labels and tie-breaking inputs before attributing either discrepancy to a cause. Preserve the archived outputs when doing so.

## Model provenance and safe replay

The [two-model annotation script](acii-2025/analyze_VAL_with_llms.py) currently specifies GPT-4o mini and Claude 3.5 Sonnet. Its output keys are shorter historical labels. The [third annotation path](acii-2025/analyze_VAL_with_gemini.py) configures Gemini 2.0 Flash. A field name or today's script defaults cannot independently identify the exact deployment that generated each archived response. Preserve model IDs and run dates in any new experiment.

The original fusion entry point writes to the saved output path. Use the read-only checker above to preserve the comparison target. Regenerating annotations is a different experiment that requires permission to use the underlying data and may incur provider charges.

## Cite this work

```bibtex
@inproceedings{llm-ensemble-affective-tutoring-2025,
  title={Ensembling Large Language Models to Characterize Affective Dynamics in Student–AI Tutor Dialogues},
  author={Chenyu Zhang and Sharifa Alghowinem and Cynthia Breazeal},
  booktitle={Proceedings of the ACII 2025 Late Breaking},
  year={2025}
}
```

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
