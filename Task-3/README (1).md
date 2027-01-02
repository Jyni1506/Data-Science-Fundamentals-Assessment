# Bank Customer Churn Analysis

Analysis of 10,000 bank customers to find out which groups are most likely to leave.

## Files

| File | Purpose |
| --- | --- |
| `Churn_Modelling.csv` | Original dataset |
| `01_explore_data.py` | Structure, data types, distributions, missing values, duplicates, correlations |
| `02_clean_preprocess.py` | Cleaning, outlier flags, new features. Creates `churn_cleaned.csv` |
| `03_eda_analysis.py` | Churn rates by group, t-tests, chi-square tests |
| `04_visualizations.py` | Six charts, saved in `charts/` |
| `05_insights.py` | High-risk segments and recommendations. Creates `risk_segments.csv` |

## Setup

You need Python 3 and these libraries:

```bash
pip install pandas numpy scipy matplotlib seaborn
```

## How to run

Open a terminal in this folder and run the scripts in order:

```bash
python 01_explore_data.py
python 02_clean_preprocess.py
python 03_eda_analysis.py
python 04_visualizations.py
python 05_insights.py
```

Scripts 03 to 05 need `churn_cleaned.csv`, so run script 02 before them.

## Main columns

- `Exited`: 1 = customer left, 0 = stayed (the target)
- `IsActiveMember`, `HasCrCard`: 1 = yes, 0 = no
- `NumOfProducts`: number of bank products held
- `Tenure`: length of the customer relationship, assumed to be in years

## Key findings

- Overall churn rate is 20.4%.
- Churn is higher for ages 41–60, customers in Germany, women, inactive members and holders of 3 or 4 products.
- Inactive customers aged 51–60 are the highest-risk group.

## Limitations

The results show associations, not causes. The data has no dates and no reason for leaving.
