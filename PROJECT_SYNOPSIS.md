# Project Synopsis

## Title
AI-Powered Network Intrusion Detection and Prevention System Using Ensemble Machine Learning

## Abstract
The project develops a dataset-driven Network Intrusion Detection System that classifies network-flow records as normal or malicious and, where labels permit, identifies attack families. UNSW-NB15 and NSL-KDD are used as benchmark datasets. Data cleaning and categorical encoding are fitted on training data, after which XGBoost, LightGBM and CatBoost are trained and compared. Evaluation includes accuracy, macro precision, macro recall, macro F1, per-class classification reports, confusion matrices and training time. The best model by macro F1 is saved and exposed through a Streamlit dashboard that accepts a CSV of network-flow features, displays predicted classes and attack counts, and exports a prediction report.

## Problem Statement
Signature-based detection can struggle with previously unseen patterns and evolving traffic. This project investigates supervised machine-learning classifiers on labelled benchmark network traffic and provides a clear reporting interface for security analysis.

## Objectives
- Prepare benchmark intrusion datasets for machine learning.
- Train and compare three gradient-boosting classifiers.
- Support binary and multiclass prediction.
- Evaluate minority attack classes using macro and per-class metrics.
- Present predictions and experimental reports in a dashboard.

## Expected Outcome
A reproducible ML training pipeline, saved classifier, dashboard, model comparison report and confusion-matrix visualizations. Actual performance values will be populated only after training on the selected dataset.

## Scope and Limitation
This is an offline, dataset-based defensive prototype. It does not perform penetration testing, generate attacks, inspect live packets, or automatically block network traffic. Production deployment requires authorized traffic collection, monitoring, security review and additional validation.
