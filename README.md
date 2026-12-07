# Comparative Machine Learning Literature Review

A structured comparison of published studies using a research evidence matrix. The workbook supports inspection of modelling methods, evaluation metrics, publication dates, sample sizes and source characteristics.

[Comparison workbook](Research%20Methods%20Assignment%202.xlsx)

![Regression method filter](Filtered%20Images/Filtering%20-%20Regression%20Analysis.PNG)

Differences in datasets, validation protocols and research questions constrain direct comparisons. The recorded filters are aids to critical reading, not a meta-analysis or a systematic review with independently verified screening. Third-party research remains attributed to its authors.

## Reproduce the evidence summary

```bash
python -m pip install pandas==2.2.3 openpyxl==3.1.5 matplotlib==3.10.8
python review_matrix.py
```

The script locates the source table's header, validates distinct study identifiers and analyses the full evidence table once. The six filtered workbook views are not separate studies. The report and chart are written to `results/`.

## Findings from the recorded matrix

The [verified execution](https://github.com/LeonardLeo/Comparative-Machine-Learning-Literature-Review/actions/runs/47797905708) identified ten studies published between 2016 and 2023. Four were recorded as using regression; six were not. All ten had a recorded method and evaluation measure.

| Recorded reviewer judgement | Studies |
| --- | ---: |
| Convincing | 5 |
| Somewhat convincing | 1 |
| Not convincing | 4 |

The judgements reflect the original reviewer's assessments, not an independent or standardised risk-of-bias evaluation. The recorded measures should be interpreted in the context of the prediction target, available features and validation protocol of each paper. The [generated chart and JSON report](https://github.com/LeonardLeo/Comparative-Machine-Learning-Literature-Review/actions/runs/47797905708/artifacts/16050022369) describe the evidence matrix; they do not pool incompatible predictive scores.
