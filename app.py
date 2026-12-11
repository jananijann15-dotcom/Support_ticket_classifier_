
import streamlit as st
from pathlib import Path

# Project path
BASE_DIR = Path(__file__).resolve().parent
CSS_PATH = BASE_DIR / "assets" / "style.css"

# Page configuration
st.set_page_config(
    page_title="TicketAI | Support Intelligence",
    page_icon="🎫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
with open(CSS_PATH, "r", encoding="utf-8") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )

# Sidebar branding
with st.sidebar:
    st.markdown("## 🎫 TicketAI")
    st.caption("Intelligent Support Analytics")
    st.divider()
    st.markdown("### AI Support System")
    st.caption("Machine Learning Powered")
    st.caption("NLP + TF-IDF + Logistic Regression")

# Main heading
st.markdown(
    '<div class="dashboard-title">Welcome to TicketAI ✨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'An intelligent platform for customer support ticket classification '
    'and analytics.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# Introduction
st.markdown("## 🚀 Your Support Intelligence Platform")

st.write(
    "TicketAI automatically analyzes customer support ticket descriptions "
    "and predicts their categories using a trained machine learning model."
)

# Feature cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="glass-card">
            <h3>🤖 AI Classification</h3>
            <p>Predict ticket categories using Natural Language Processing.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="glass-card">
            <h3>📊 Smart Analytics</h3>
            <p>Explore ticket patterns, priorities and customer support trends.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="glass-card">
            <h3>🕘 Prediction History</h3>
            <p>Review previous predictions and download saved records.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

st.info(
    "Use the navigation menu in the sidebar to explore Dashboard, "
    "Ticket Classifier, Analytics, Prediction History and About Model."
)

st.caption("TicketAI | AI-Powered Support Ticket Classification System")
