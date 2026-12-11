
import json
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_PATH = BASE_DIR / "reports" / "evaluation_results.json"
CSS_PATH = BASE_DIR / "assets" / "style.css"

# Page configuration
st.set_page_config(
    page_title="About Model | TicketAI",
    page_icon="🤖",
    layout="wide"
)

# Load CSS
if CSS_PATH.exists():
    with open(CSS_PATH, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

# Sidebar
with st.sidebar:
    st.markdown("## 🎫 TicketAI")
    st.caption("Intelligent Support Analytics")
    st.divider()
    st.success("Model Information")

# Page heading
st.markdown(
    '<div class="dashboard-title">About the AI Model 🤖</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Understand the machine learning model, its workflow and evaluation results.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# Model information
st.subheader("🧠 Model Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Algorithm", "Logistic Regression")

with col2:
    st.metric("Text Processing", "TF-IDF")

with col3:
    st.metric("Maximum Features", "5,000")

st.markdown(
    """
    <div class="glass-card">
        <h3>How does TicketAI work?</h3>
        <p><b>1. Input:</b> A support ticket description is entered.</p>
        <p><b>2. Text Cleaning:</b> The text is converted into a clean,
        consistent format.</p>
        <p><b>3. TF-IDF:</b> The text is converted into numerical features
        that the model can understand.</p>
        <p><b>4. Classification:</b> Logistic Regression predicts the
        most likely ticket category.</p>
        <p><b>5. Result:</b> The predicted category and estimated confidence
        are displayed.</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# Training information
st.subheader("⚙️ Training Configuration")

training_data = pd.DataFrame({
    "Setting": [
        "Machine Learning Algorithm",
        "Feature Extraction",
        "Maximum TF-IDF Features",
        "Training / Testing Split",
        "Random State"
    ],
    "Value": [
        "Logistic Regression",
        "TF-IDF Vectorizer",
        "5,000",
        "80% / 20%",
        "42"
    ]
})

st.dataframe(
    training_data,
    use_container_width=True,
    hide_index=True
)

st.divider()

# Evaluation results
st.subheader("📊 Model Evaluation Results")

if REPORT_PATH.exists():

    try:
        with open(REPORT_PATH, "r", encoding="utf-8") as file:
            results = json.load(file)

        accuracy = results.get("accuracy")
        report = results.get("classification_report", {})
        matrix = results.get("confusion_matrix")

        if accuracy is not None:
            st.metric(
                "Model Accuracy",
                f"{float(accuracy) * 100:.2f}%"
            )
        else:
            st.info("Accuracy information is not available in the report.")

        # Classification report
        if isinstance(report, dict) and report:

            st.subheader("Classification Report")

            report_rows = []

            for category, values in report.items():

                if isinstance(values, dict):
                    report_rows.append({
                        "Category": category,
                        "Precision": values.get("precision"),
                        "Recall": values.get("recall"),
                        "F1 Score": values.get("f1-score"),
                        "Support": values.get("support")
                    })

            if report_rows:
                report_df = pd.DataFrame(report_rows)

                st.dataframe(
                    report_df,
                    use_container_width=True,
                    hide_index=True
                )

                # Category-wise F1 score chart
                category_df = report_df[
                    ~report_df["Category"].isin(
                        ["accuracy", "macro avg", "weighted avg"]
                    )
                ].copy()

                if not category_df.empty:
                    category_df["F1 Score"] = pd.to_numeric(
                        category_df["F1 Score"],
                        errors="coerce"
                    )

                    fig = px.bar(
                        category_df,
                        x="Category",
                        y="F1 Score",
                        title="F1 Score by Ticket Category",
                        color="F1 Score",
                        color_continuous_scale="Teal"
                    )

                    fig.update_layout(
                        template="plotly_white",
                        yaxis_range=[0, 1],
                        xaxis_title="Ticket Category",
                        yaxis_title="F1 Score"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

        # Confusion matrix
        if matrix is not None:

            st.subheader("Confusion Matrix")

            matrix_df = pd.DataFrame(matrix)

            fig = px.imshow(
                matrix_df,
                text_auto=True,
                aspect="auto",
                title="Actual vs Predicted Categories",
                color_continuous_scale="Teal"
            )

            fig.update_layout(
                template="plotly_white",
                xaxis_title="Predicted Category",
                yaxis_title="Actual Category"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    except (json.JSONDecodeError, OSError, TypeError, ValueError) as error:
        st.error(f"Could not read the evaluation report: {error}")

else:
    st.warning(
        "Evaluation report not found. "
        "Run evaluate.py from the project folder to generate it."
    )

st.divider()

# Important note
st.info(
    "Note: Prediction confidence is a model estimate. "
    "It does not guarantee that a prediction is correct. "
    "Always review important support tickets."
)

st.caption("TicketAI | AI-Powered Support Ticket Classification")
