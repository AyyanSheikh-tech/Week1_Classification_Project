# Week 1: Predicting Large Shop Orders

Can we predict whether a shop order will contain 3 or more units? **No, not with this data.**
The model matched the baseline (71.79% accuracy) and caught 0 of 11 large orders.
Data is synthetic. Start with `Project_Report.pdf`, then `walkthrough/Walkthrough.md`.

## Contents
| Path | What is in it |
|---|---|
| `Project_Report.pdf` | One-page report |
| `walkthrough/` | Screenshots with captions |
| `data/` | Raw data, generator, cleaned data, preparation log |
| `day1_exploration/` | Data profile, charts, findings |
| `day2_preparation/` | Cleaning and feature preparation |
| `day3_model/` | Baseline vs model, confusion matrix |
| `day4_error_analysis/` | Metrics, accuracy trap, errors, balanced model |
| `reproduce.py` | Rebuilds the headline results from raw data |

## How to run
Python 3.12 or newer. In this folder:

```bash
pip install -r requirements.txt
python reproduce.py
```

Expected: baseline and logistic regression both 71.79% accuracy, large recall 0%;
balanced model 53.85% accuracy, 18.18% recall; last line `All headline numbers reproduced.`

To rerun a day's notebook, open it from inside its own folder and choose Run All.
