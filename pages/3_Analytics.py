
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
    st.success("Analytics Connected")

# Page heading
st.markdown(
    '<div class="dashboard-title">Business Analytics 📊</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Explore customer support trends and discover useful insights.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# Filters
st.subheader("🔎 Filter Tickets")

col1, col2 = st.columns(2)

with col1:
    categories = sorted(df["Ticket Type"].dropna().unique().tolist())

    selected_categories = st.multiselect(
        "Select Ticket Categories",
        categories,
        default=categories
    )

with col2:
    priorities = sorted(df["Ticket Priority"].dropna().unique().tolist())

    selected_priorities = st.multiselect(
        "Select Ticket Priorities",
        priorities,
        default=priorities
    )

# Filter dataset
filtered_df = df[
    df["Ticket Type"].isin(selected_categories) &
    df["Ticket Priority"].isin(selected_priorities)
]

st.divider()

# Summary metrics
st.subheader("📌 Analytics Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Filtered Tickets", f"{len(filtered_df):,}")

with col2:
    st.metric(
        "Categories",
        filtered_df["Ticket Type"].nunique()
    )

with col3:
    st.metric(
        "Priority Types",
        filtered_df["Ticket Priority"].nunique()
    )

if filtered_df.empty:
    st.warning("No tickets match the selected filters.")

else:
    st.divider()

    # Category analysis
    st.subheader("📊 Category Analysis")

    category_data = (
        filtered_df["Ticket Type"]
        .value_counts()
        .reset_index()
    )

    category_data.columns = ["Category", "Tickets"]

    fig = px.bar(
        category_data,
        x="Category",
        y="Tickets",
        color="Tickets",
        color_continuous_scale=["#C0DCD2", "#294F4C"],
        title="Tickets by Category",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Priority and status analysis
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Priority Analysis")

        priority_data = (
            filtered_df["Ticket Priority"]
            .value_counts()
            .reset_index()
        )

        priority_data.columns = ["Priority", "Tickets"]

        fig = px.pie(
            priority_data,
            names="Priority",
            values="Tickets",
            hole=0.55,
            color_discrete_sequence=[
                "#294F4C",
                "#456D67",
                "#79AFA0",
                "#C0DCD2"
            ]
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Status Analysis")

        status_data = (
            filtered_df["Ticket Status"]
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["Status", "Tickets"]

        fig = px.bar(
            status_data,
            x="Status",
            y="Tickets",
            color="Tickets",
            color_continuous_scale=["#C0DCD2", "#294F4C"],
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

    # Product analysis
    st.divider()

    st.subheader("🛍️ Product-wise Ticket Analysis")

    product_data = (
        filtered_df["Product Purchased"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    product_data.columns = ["Product", "Tickets"]

    fig = px.bar(
        product_data,
        x="Tickets",
        y="Product",
        orientation="h",
        color="Tickets",
        color_continuous_scale=["#C0DCD2", "#294F4C"],
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Customer satisfaction
    st.divider()

    st.subheader("⭐ Customer Satisfaction Analysis")

    satisfaction = pd.to_numeric(
        filtered_df["Customer Satisfaction Rating"],
        errors="coerce"
    ).dropna()

    if not satisfaction.empty:

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Average Satisfaction",
                f"{satisfaction.mean():.2f} / 5"
            )

        with col2:
            st.metric(
                "Rated Tickets",
                len(satisfaction)
            )

        rating_counts = (
            satisfaction.value_counts()
            .sort_index()
            .reset_index()
        )

        rating_counts.columns = ["Rating", "Tickets"]

        fig = px.bar(
            rating_counts,
            x="Rating",
            y="Tickets",
            color="Tickets",
            color_continuous_scale=["#C0DCD2", "#294F4C"],
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No satisfaction ratings available for these filters.")

    # Download filtered dataset without personal details
    st.divider()

    st.subheader("📥 Export Analytics Data")

    safe_columns = [
        "Ticket ID",
        "Ticket Type",
        "Ticket Priority",
        "Ticket Status",
        "Product Purchased"
    ]

    export_df = filtered_df[safe_columns]

    csv_data = export_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Ticket Data",
        data=csv_data,
        file_name="ticket_analytics.csv",
        mime="text/csv"
    )

st.caption("TicketAI | Business Intelligence & Support Analytics")
