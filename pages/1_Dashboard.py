
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "processed" / "cleaned_tickets.csv"
CSS_PATH = BASE_DIR / "assets" / "style.css"

# Load CSS
with open(CSS_PATH, "r", encoding="utf-8") as file:
    st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

# Sidebar
with st.sidebar:
    st.markdown("## 🎫 TicketAI")
    st.caption("Intelligent Support Analytics")
    st.divider()
    st.success("Model Dataset Connected")
    st.caption("AI-Powered Support System")

# Page heading
st.markdown(
    '<div class="dashboard-title">Dashboard Overview 👋</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Monitor your customer support tickets and explore insights.'
    '</div>',
    unsafe_allow_html=True
)

# Calculate metrics
total_tickets = len(df)
total_categories = df["Ticket Type"].nunique()
total_priorities = df["Ticket Priority"].nunique()
total_statuses = df["Ticket Status"].nunique()

# Metric cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Tickets", f"{total_tickets:,}")

with col2:
    st.metric("Ticket Categories", total_categories)

with col3:
    st.metric("Priority Types", total_priorities)

with col4:
    st.metric("Ticket Statuses", total_statuses)

st.divider()

# Charts section
st.subheader("📊 Ticket Analytics")

left_col, right_col = st.columns(2)

with left_col:
    st.markdown("#### Ticket Type Distribution")

    type_counts = (
        df["Ticket Type"]
        .value_counts()
        .reset_index()
    )

    type_counts.columns = ["Ticket Type", "Count"]

    fig = px.bar(
        type_counts,
        x="Ticket Type",
        y="Count",
        color="Count",
        color_continuous_scale=["#C0DCD2", "#294F4C"],
        template="plotly_white"
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="Ticket Category",
        yaxis_title="Number of Tickets",
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(fig, use_container_width=True)

with right_col:
    st.markdown("#### Ticket Priority Distribution")

    priority_counts = (
        df["Ticket Priority"]
        .value_counts()
        .reset_index()
    )

    priority_counts.columns = ["Priority", "Count"]

    fig = px.pie(
        priority_counts,
        names="Priority",
        values="Count",
        hole=0.55,
        color_discrete_sequence=[
            "#294F4C",
            "#456D67",
            "#79AFA0",
            "#C0DCD2"
        ]
    )

    fig.update_layout(
        template="plotly_white",
        margin=dict(l=10, r=10, t=20, b=10)
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Ticket status
st.subheader("📌 Ticket Status Overview")

status_counts = (
    df["Ticket Status"]
    .value_counts()
    .reset_index()
)

status_counts.columns = ["Status", "Count"]

st.bar_chart(
    status_counts.set_index("Status"),
    color="#456D67"
)

st.divider()

# Dataset preview - exclude personal information
st.subheader("📁 Dataset Overview")

preview_columns = [
    "Ticket ID",
    "Ticket Type",
    "Ticket Priority",
    "Ticket Status"
]

st.dataframe(
    df[preview_columns].head(10),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Showing the first 10 records. Customer personal information is hidden."
)

st.success("Dashboard loaded successfully!")
