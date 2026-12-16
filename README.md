# Affect in student and AI tutor dialogues

For each dialogue turn, three models supply ranked judgments. The ensemble pools valence, arousal and learning estimates within each model, averages valid model scores and votes on emotion labels. This repository accompanies the ACII 2025 Late Breaking paper.

**Paper**
*Ensembling Large Language Models to Characterize Affective Dynamics in Student–AI Tutor Dialogues*
Chenyu Zhang, Sharifa Alghowinem and Cynthia Breazeal · ACII 2025 Late Breaking

## Follow the analysis

[Fusion](acii-2025/fuse_ensemble.py) operates on saved annotations. [Agreement](acii-2025/affect_agreement.py) compares raters, and [temporal analysis](acii-2025/temporal_affect_analysis.py) follows changes within sessions. The public text is masked. Use the read-only check below because running the original fusion script writes to the archived output path.

The archived [two-model agreement table](acii-2025/pytutor_chat_messages_with_llm_analysis.affect_agreement_summary.tsv) reports Pearson correlations of 0.620 for valence and 0.192 for arousal. These are historical figures.

The [semester summary](acii-2025/affect_semester_summary.txt) is historical. It reports 4,387 neutral user turns. Replaying saved annotations evaluates the fusion step only. It cannot validate the original model judgments against the hidden dialogues.

## Offline check

```sh
python3 acii-2025/check_fusion.py
```

## Reproduction notes

All 16,986 aligned turns matched on the three numeric fields at 1e-9 absolute or relative tolerance. Two emotion labels differ at one-based rows 2,674 and 9,169. The checker exits with status 1 on discrepancies. Both archived files remain intact.

[Paper and citation at the original revision](https://github.com/thechenyuzhang/llm-ensemble-affective-tutoring/blob/5e68562cbe8bdc4fa3cf3ca11f4ff1ad1a1ef2f8/README.md)

## Citation

If you use this code in your research, please cite our paper:

```bibtex
@inproceedings{llm-ensemble-affective-tutoring-2025,
  title={Ensembling Large Language Models to Characterize Affective Dynamics in Student–AI Tutor Dialogues},
  author={Chenyu Zhang and Sharifa Alghowinem and Cynthia Breazeal},
  booktitle={Proceedings of the ACII 2025 Late Breaking},
  year={2025}
}
```
