from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "artifacts" / "best_nids_model.joblib"
REPORT_PATH = ROOT / "reports" / "training_report.json"

st.set_page_config(page_title="AI NIDS Security Dashboard", page_icon="🛡️", layout="wide")
st.title("🛡️ AI-Powered Network Intrusion Detection System")
st.caption("Defensive ML dashboard | UNSW-NB15 / NSL-KDD compatible")

if not MODEL_PATH.exists():
    st.warning("No trained model found. Train a model first using the command shown in the Project Setup section.")
    st.code("python src/train.py --data data/your_dataset.csv --target label --mode binary")
    st.stop()

bundle = joblib.load(MODEL_PATH)
model, prep, encoder = bundle["model"], bundle["preprocessor"], bundle["label_encoder"]
st.sidebar.header("Model information")
st.sidebar.write(f"**Selected model:** {bundle['model_name']}")
st.sidebar.write(f"**Task:** {bundle['mode'].title()} classification")
st.sidebar.write(f"**Training target:** {bundle['target_column']}")

tab1, tab2, tab3 = st.tabs(["Live CSV Analysis", "Training Performance", "Security Reports"])

with tab1:
    st.subheader("Analyze network-flow records")
    uploaded = st.file_uploader("Upload a CSV containing the same input features used during training", type=["csv"])
    if uploaded:
        data = pd.read_csv(uploaded, low_memory=False)
        data = data.drop(columns=[bundle["target_column"]], errors="ignore")
        missing = [c for c in bundle["feature_columns"] if c not in data.columns]
        if missing:
            st.error(f"Missing required training features ({len(missing)}): {', '.join(missing[:15])}")
        else:
            X = data[bundle["feature_columns"]].copy()
            for c in X.columns:
                if X[c].dtype == "object":
                    X[c] = X[c].fillna("Unknown").astype(str)
                else:
                    X[c] = pd.to_numeric(X[c], errors="coerce")
            Xt = prep.transform(X)
            pred = np.asarray(model.predict(Xt)).reshape(-1).astype(int)
            labels = encoder.inverse_transform(pred)
            output = data.copy()
            output["Predicted_Class"] = labels
            output["Security_Status"] = np.where(
                np.char.lower(labels.astype(str)) == "normal", "Normal", "Potential Attack"
            )
            st.metric("Records analyzed", f"{len(output):,}")
            a, b = st.columns(2)
            a.metric("Potential attacks", f"{(output['Security_Status'] == 'Potential Attack').sum():,}")
            b.metric("Normal records", f"{(output['Security_Status'] == 'Normal').sum():,}")
            counts = output["Predicted_Class"].value_counts()
            st.bar_chart(counts)
            st.dataframe(output.head(500), use_container_width=True)
            st.download_button("Download prediction report (CSV)",
                               output.to_csv(index=False).encode("utf-8"),
                               file_name="nids_predictions.csv", mime="text/csv")
            st.info("Predictions are decision-support signals. Validate alerts before taking operational action.")

with tab2:
    st.subheader("Model evaluation")
    if REPORT_PATH.exists():
        report = json.loads(REPORT_PATH.read_text())
        st.write(f"Dataset: **{report['dataset']}** | Target: **{report['target_column']}** | "
                 f"Rows: **{report['rows_used']:,}** | Features: **{report['features']}**")
        metric_rows = []
        for name, m in report["models"].items():
            metric_rows.append({"Model": name, "Accuracy": m["accuracy"],
                                "Precision (macro)": m["precision_macro"],
                                "Recall (macro)": m["recall_macro"],
                                "F1 (macro)": m["f1_macro"],
                                "Train time (s)": m["training_seconds"]})
        metrics = pd.DataFrame(metric_rows).set_index("Model")
        st.dataframe(metrics.style.format("{:.4f}"), use_container_width=True)
        st.bar_chart(metrics[["Accuracy", "Precision (macro)", "Recall (macro)", "F1 (macro)"]])
        st.success(f"Best model by macro F1: {report['best_model']}")
        for name in report["models"]:
            img = ROOT / "reports" / f"confusion_matrix_{name.lower()}.png"
            if img.exists():
                with st.expander(f"{name} confusion matrix"):
                    st.image(str(img), use_container_width=True)
    else:
        st.info("Train models to populate evaluation metrics and confusion matrices.")

with tab3:
    st.subheader("Generated reports")
    for filename in ["training_report.txt", "training_report.json", "model_comparison.csv"]:
        p = ROOT / "reports" / filename
        if p.exists():
            st.download_button(f"Download {filename}", p.read_bytes(), file_name=filename)
    st.markdown("""
    **Included report contents**
    - Dataset and target-column details
    - Accuracy, macro precision, macro recall and macro F1
    - Per-class precision, recall and F1
    - Confusion matrices for each trained model
    - Model training-time comparison
    """)
