# Can a tutor tell when a learner is frustrated?

**[ACII 2025 Late Breaking paper](https://arxiv.org/abs/2510.13862)** · Chenyu Zhang, Sharifa Alghowinem and Cynthia Breazeal

Imagine a student types “Wait, why?” A tutor could offer a hint or let the student pursue a productive question. How much should that decision depend on a model's reading of the student's emotion?

In our study we combined three models' judgments across **16,986 PyTutor turns** from two semesters involving **261 undergraduates at three U.S. institutions**. A separate check of the archived data shows how much the speaker matters. Two of the models chose the same top emotion on **43.1%** of comparable turns. Restrict the comparison to user turns and the figure rises to **54.0%**.

![Valence correlation is 0.620 and arousal correlation is 0.192. Top emotion agreement is 43.1%.](docs/project-overview.png)

**My role** · As first author, I shared the [analysis archive](https://github.com/thechenyuzhang/llm-ensemble-affective-tutoring/tree/5e68562cbe8bdc4fa3cf3ca11f4ff1ad1a1ef2f8/acii-2025) for our study, including the code that combines judgments and follows changes in affect over time. The role-level comparison below is a separate analysis of those saved judgments.

## Whose turns are we counting?

The [pairwise analysis](acii-2025/affect_agreement.py) compares the top Claude and GPT judgments after lowercasing the labels. It accepts any speaker role. The breakdown below separates the counts by role to show how closely the pooled result describes the learner side of a conversation.

| Role in the saved data | Comparable turns | Exact matches | Match rate |
|---|---:|---:|---:|
| `user` | 6,402 | 3,459 | 54.0% |
| `assistant` | 5,187 | 1,533 | 29.6% |
| `student assessor` | 3 | 1 | Too few to interpret |
| **All roles** | **11,592** | **4,993** | **43.1%** |

Both the language and the mix of emotion labels may vary by role. The difference alone cannot tell us which model read the conversation correctly.

The [saved comparison](acii-2025/pytutor_chat_messages_with_llm_analysis.affect_agreement_summary.tsv) gives Cohen's κ of **0.310** for the emotion labels. The models tracked how positive or negative a turn sounded more closely (valence, Pearson *r* = 0.620) than how activated it sounded (arousal, *r* = 0.192). For a tutor deciding how urgently to respond, that weaker signal matters.

## From individual judgments to an emotion sequence

We asked Claude, GPT and Gemini for ranked judgments. The [fusion code](acii-2025/fuse_ensemble.py) treats the order of a list differently depending on the question.

<details>
<summary>Inspect the voting rule, rank weights and session boundaries</summary>

| Output | How one model contributes | How models combine |
|---|---|---|
| Valence, arousal and learning | Three complete judgments receive weights of 3/6, 2/6 and 1/6 | Average the available model estimates |
| Emotion label | A model votes once for each distinct label anywhere in its list | Choose the most votes, then higher mean valence among supporting models, then alphabetical order |

A second-ranked label shared across models can win even when their first choices differ. The [affect summary](acii-2025/affect_semester_summary.txt) counts 3,033 user turns labeled confusion and 778 labeled frustration. The [temporal analysis](acii-2025/temporal_affect_analysis.py) follows user turns within sessions, separating them at gaps of at least 60 minutes by default and dropping single-turn sessions. A brief exchange can therefore contribute to a label count while contributing no transition.

</details>

The [replay check](acii-2025/check_fusion.py) tests whether the archived annotations regenerate the fused values. The saved and recomputed valence, arousal and learning fields agree across all 16,986 turns within numeric tolerance. **Two categorical labels differ.** Both occur where every candidate received just one vote. A tutor that sees only the winning label would lose that information.

A stronger test would compare each model and the ensemble against independent ratings for the same turns, keeping all turns from one learner together when estimating uncertainty. Model agreement alone cannot validate a learner's emotional state.

<details>
<summary>Recount the role split using Python 3 and the masked archive</summary>

Run from the repository root. This reads only the saved annotations and prints counts. Of 16,986 turns, 4,122 lack at least one analysis and 1,272 more lack a required top-ranked field. Missing judgments stay outside the match denominator.

```sh
python3 - <<'PY'
import json
from collections import Counter
from pathlib import Path

rows = json.loads(Path("acii-2025/pytutor_chat_messages_with_llm_analysis.json").read_text())
eligible, matches = Counter(), Counter()
required = {"emotion_label", "valence", "arousal"}
for row in rows:
    left, right = row.get("claude_sonnet_analysis"), row.get("gpt4_analysis")
    if not left or not right or not required.issubset(left[0]) or not required.issubset(right[0]):
        continue
    role = row["role"]
    eligible[role] += 1
    matches[role] += left[0]["emotion_label"].lower() == right[0]["emotion_label"].lower()
for role in eligible:
    print(role, matches[role], eligible[role])
PY
```

</details>

<details>
<summary>Replay the three-model calculation and investigate the two mismatches</summary>

From the repository root with Python 3.9 or newer, run the read-only check.

```sh
python3 acii-2025/check_fusion.py
```

The checker verifies role, timestamp and user identifier in file order and compares numeric values at absolute or relative tolerance `1e-9`. Expect exit code 1 for the two different emotion labels. Row numbers start at 1.

| Row | Candidates tied at one vote | Mean valence supporting each of the two selected labels |
|---|---:|---:|
| 2,674 | 9 | 7.2 |
| 9,169 | 8 | 7.2 |

All six model iteration orders reproduced these same two mismatches in a local check. The original cause remains unresolved. The differences affect categorical summaries that include those rows. They leave the separate two-model comparison unchanged.

The [Claude and GPT annotation code](acii-2025/analyze_VAL_with_llms.py) specifies Claude 3.5 Sonnet and GPT-4o mini. The [Gemini path](acii-2025/analyze_VAL_with_gemini.py) specifies Gemini 2.0 Flash. The archived field names alone cannot identify exact deployment versions. Student text is masked, so the original judgments cannot be regenerated from the public dialogue text. New annotation requires appropriate data access and may incur provider charges.

The fusion script itself writes to the archived target. Keep that file intact for replay. [Aggregate analysis](acii-2025/pytutor_affect_analysis.py) and [grouping by user](acii-2025/group_by_user_id.py) are separate downstream steps.

</details>

## Cite this work

<details>
<summary>Copy the BibTeX entry</summary>

```bibtex
@inproceedings{llm-ensemble-affective-tutoring-2025,
  title={Ensembling Large Language Models to Characterize Affective Dynamics in Student–AI Tutor Dialogues},
  author={Chenyu Zhang and Sharifa Alghowinem and Cynthia Breazeal},
  booktitle={Proceedings of the ACII 2025 Late Breaking},
  year={2025}
}
```

</details>

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
