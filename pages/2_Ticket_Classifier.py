

import streamlit as st
import pandas as pd
import joblib
import sys

from pathlib import Path
from datetime import datetime

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "models"
HISTORY_PATH = BASE_DIR / "reports" / "prediction_history.csv"
CSS_PATH = BASE_DIR / "assets" / "style.css"

# ==========================================
# 2. LOAD CSS
# ==========================================

if CSS_PATH.exists():
    with open(CSS_PATH, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

# ==========================================
# 3. LOAD ML MODEL
# ==========================================

@st.cache_resource
def load_model():

    model = joblib.load(MODEL_DIR / "ticket_model.pkl")

    vectorizer = joblib.load(
        MODEL_DIR / "tfidf_vectorizer.pkl"
    )

    return model, vectorizer


model, vectorizer = load_model()

# ==========================================
# 4. IMPORT FUNCTIONS
# ==========================================

sys.path.insert(0, str(BASE_DIR))

from src.preprocessing.clean_text import clean_text
from src.urgency import predict_urgency

# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown("## 🎫 TicketAI")
    st.caption("Intelligent Support Analytics")
    st.divider()
    st.success("AI Model Connected")
    st.success("Urgency Detection Ready")

# ==========================================
# 6. PAGE HEADING
# ==========================================

st.markdown(
    '<div class="dashboard-title">AI Ticket Classifier 🤖</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Predict ticket categories and urgency using AI and keyword rules.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 7. SAMPLE TICKETS
# ==========================================

st.subheader("✨ Try a Sample Ticket")

samples = {
    "Payment Issue": (
        "My payment was successful but the amount was deducted "
        "and my order was not confirmed."
    ),

    "Refund Request": (
        "I returned my product but I have not received my refund yet."
    ),

    "Login Problem": (
        "I am unable to log into my account even after entering "
        "the correct password."
    ),

    "Delivery Issue": (
        "My order has not been delivered even though the expected "
        "delivery date has passed."
    ),

    "Urgent Request": (
        "This is urgent. Please resolve my payment issue immediately."
    )
}

selected_sample = st.selectbox(
    "Choose a sample description",
    ["Select a sample"] + list(samples.keys())
)

# ==========================================
# 8. TICKET INPUT
# ==========================================

st.subheader("📝 Ticket Description")

default_text = (
    samples[selected_sample]
    if selected_sample != "Select a sample"
    else ""
)

ticket_text = st.text_area(
    "Describe the customer's issue",
    value=default_text,
    placeholder="Enter the customer support ticket...",
    height=160
)

# ==========================================
# 9. ANALYZE TICKET
# ==========================================

if st.button("🚀 Analyze Ticket", use_container_width=True):

    if not ticket_text.strip():

        st.warning("Please enter a ticket description.")

    else:

        cleaned_text = clean_text(ticket_text)

        if not cleaned_text:

            st.warning("Please enter a valid ticket description.")

        else:

            with st.spinner("AI is analyzing the ticket..."):

                # Category prediction using ML
                features = vectorizer.transform([cleaned_text])

                prediction = model.predict(features)[0]

                probabilities = model.predict_proba(features)[0]

                classes = model.classes_

                confidence = max(probabilities) * 100

                # Urgency prediction using keyword rules
                urgency = predict_urgency(ticket_text)

                # Save prediction history
                HISTORY_PATH.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                new_record = pd.DataFrame([{
                    "Ticket Description": ticket_text,
                    "Predicted Category": prediction,
                    "Urgency": urgency,
                    "Confidence": round(confidence, 2),
                    "Date": datetime.now().strftime(
                        "%d-%m-%Y %H:%M:%S"
                    )
                }])

                if HISTORY_PATH.exists():

                    try:
                        old_history = pd.read_csv(HISTORY_PATH)

                    except pd.errors.EmptyDataError:
                        old_history = pd.DataFrame()

                    updated_history = pd.concat(
                        [old_history, new_record],
                        ignore_index=True
                    )

                else:

                    updated_history = new_record

                updated_history.to_csv(
                    HISTORY_PATH,
                    index=False
                )

            # ==================================
            # 10. DISPLAY RESULTS
            # ==================================

            st.divider()

            st.subheader("🎯 AI Prediction Results")

            st.success("Ticket analysis completed!")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Predicted Category",
                    prediction
                )

            with col2:
                st.metric(
                    "Prediction Confidence",
                    f"{confidence:.2f}%"
                )

            with col3:
                st.metric(
                    "Ticket Urgency",
                    urgency
                )

            # Urgency explanation
            if urgency == "High":

                st.error("🔴 High Urgency – Requires priority attention.")

            elif urgency == "Medium":

                st.warning("🟡 Medium Urgency – Needs attention.")

            else:

                st.success("🟢 Low Urgency – Normal priority.")

            st.progress(
                int(round(confidence))
            )

            # ==================================
            # 11. PROBABILITY BREAKDOWN
            # ==================================

            st.subheader("📊 Category Probability Breakdown")

            probability_df = pd.DataFrame({
                "Category": classes,
                "Probability (%)": probabilities * 100
            }).sort_values(
                "Probability (%)",
                ascending=False
            )

            st.bar_chart(
                probability_df.set_index("Category"),
                color="#456D67"
            )

            st.caption(
                "Category confidence is a model estimate, "
                "not a guarantee of correctness. Urgency is "
                "assigned using predefined keyword rules."
            )

            st.success("Prediction saved to history!")

# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "TicketAI | AI-Powered Support Ticket Classification"
)
