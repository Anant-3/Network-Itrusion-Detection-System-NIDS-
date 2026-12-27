project submited by :-

Anant Raj Paswan (23153144018)
Devraj Kumar (23153144013) 
Rupesh Kumar (23153144014)
Anuska sinha (23152144023)

# AI-Powered Network Intrusion Detection System (NIDS)

**B.Tech CSE (Data Science) Major Project**

A defensive, dataset-driven intrusion detection project comparing **XGBoost, LightGBM and CatBoost** on labelled network-flow datasets. It supports binary (Normal/Attack) and multiclass attack-family prediction, produces evaluation reports, and provides a Streamlit dashboard for CSV analysis.

## 1. Project modules

1. Dataset loading and cleaning
2. Exploratory data preparation / categorical encoding
3. Train-test split with stratification
4. XGBoost, LightGBM and CatBoost training
5. Model comparison using accuracy, macro precision, macro recall, macro F1 and training time
6. Confusion matrices and class-wise reports
7. Saved best model selected by macro F1
8. Streamlit dashboard for uploaded CSV prediction and report downloads

The uploaded reference paper also discusses Boruta feature selection, SMOTE-ENN, an autoencoder for anomaly detection, neural-network meta-learning and integration with SIEM/IPS/SDN. These are research extensions; this runnable starter implements the three core boosting models and evaluation/dashboard pipeline first. Do not claim those extensions are implemented unless you add and test them.

## 2. Dataset preparation

Download the datasets from their official research/hosting pages:
- UNSW-NB15: https://research.unsw.edu.au/projects/unsw-nb15-dataset
- NSL-KDD: https://www.unb.ca/cic/datasets/nsl.html

Place CSV files in `data/`. Keep the original label column. The training script attempts to detect common label names (`label`, `attack_cat`, `class`). If necessary, specify the exact column with `--target`.

Recommended:
- UNSW-NB15: combine the provided training and testing CSVs only after ensuring matching columns. Preserve `attack_cat` for multiclass or `label` for binary classification.
- NSL-KDD: use the CSV version with column headers and a `class` or `label` column. If your copy has no header, add the official 41 feature names plus `class` and optional `difficulty` before training.

## 3. Installation (Windows / VS Code)

```bash
# Open terminal in the project folder
python -m venv .venv
.venv\Scripts\activate

python -m pip install --upgrade pip
pip install -r requirements.txt
```

If `catboost`, `lightgbm`, or `xgboost` installation fails, use a supported Python 3.10 or 3.11 environment and install the packages individually.

## 4. Train models

Binary detection on UNSW-NB15:
```bash
python src/train.py --data data/UNSW_NB15_training-set.csv --target label --mode binary
```

Multiclass attack-family classification (if `attack_cat` exists):
```bash
python src/train.py --data data/UNSW_NB15_training-set.csv --target attack_cat --mode multiclass
```

NSL-KDD multiclass:
```bash
python src/train.py --data data/NSL_KDD.csv --target class --mode multiclass
```

The training process creates:
- `artifacts/best_nids_model.joblib`
- `reports/training_report.json`
- `reports/training_report.txt`
- `reports/model_comparison.csv`
- `reports/confusion_matrix_*.png`

The best model is selected by **macro F1**, which is useful when attack classes are imbalanced. Results are produced by your actual run; do not copy reported scores from a paper as your own experimental results.

## 5. Run dashboard

```bash
streamlit run app.py
```

Upload a CSV with the same feature columns used during training. The dashboard displays predicted classes, normal/attack counts, a class distribution chart and a downloadable CSV report. The uploaded file should contain feature columns; any target column is ignored.

## 6. Attack categories represented

UNSW-NB15 labels include Normal and attack families such as DoS, Exploits, Fuzzers, Generic, Reconnaissance, Analysis, Backdoor, Shellcode and Worms.

NSL-KDD includes Normal and the broad families DoS, Probe, R2L and U2R. Exact labels vary by dataset file/version.

This project **detects labelled traffic records**. It does not generate attacks, exploit machines, or block live network connections.

## 7. Architecture

```text
UNSW-NB15 / NSL-KDD CSV
          |
          v
Data cleaning + missing-value handling
          |
          v
Categorical encoding + feature alignment
          |
          v
Stratified train/test split
          |
          +--------+----------+
          |        |          |
       XGBoost  LightGBM   CatBoost
          |        |          |
          +--------+----------+
                   |
                   v
       Metrics + model comparison
                   |
                   v
      Best model selected by macro F1
                   |
          +--------+---------+
          |                  |
    Saved ML model      Reports/plots
          |
          v
  Streamlit CSV prediction dashboard
```

## 8. Report structure for college submission

1. Title page
2. Certificate and declaration (college-provided formats)
3. Acknowledgement
4. Abstract
5. Introduction and problem statement
6. Literature review (include the uploaded IEEE paper)
7. Objectives and scope
8. Dataset description
9. Proposed methodology and architecture
10. Data preprocessing and feature engineering
11. ML algorithms: XGBoost, LightGBM, CatBoost
12. Implementation and dashboard
13. Experimental setup
14. Results: confusion matrix, class-wise metrics, model comparison
15. Discussion, limitations and ethical considerations
16. Conclusion and future scope
17. References
18. Appendix: installation and user manual

## 9. Important research-quality notes

- Avoid data leakage: split before fitting preprocessing transformations. This implementation does so.
- Never apply SMOTE before the train/test split. If adding SMOTE, apply it only to training data and handle sparse one-hot features appropriately.
- Report macro and per-class metrics, not accuracy alone.
- UNSW-NB15 and NSL-KDD are benchmark datasets, not substitutes for current production traffic.
- A model trained on one dataset may not transfer directly to another because feature schemas differ. Train a separate model for each dataset.
- High scores in prior papers are not guaranteed. Record the results from your own experiment and discuss limitations.
- The dashboard is an offline CSV analysis tool, not a live packet sniffer or automatic IPS.

## 10. Future enhancements

1. Boruta feature selection.
2. SMOTE-ENN on training data only.
3. Autoencoder anomaly detector for outlier/unknown-pattern flagging.
4. Stacking/meta-learner trained on out-of-fold base-model predictions.
5. SHAP explanations for individual alerts.
6. Database-backed alert history and role-based dashboard.
7. Authorized lab-only live flow ingestion and SIEM/IPS integration with human approval.

## 11. Safety and responsible use

Use this project for defensive detection, authorized datasets, and systems you own or have permission to monitor. Predictions should be reviewed by a security analyst before blocking traffic or taking other disruptive action.
