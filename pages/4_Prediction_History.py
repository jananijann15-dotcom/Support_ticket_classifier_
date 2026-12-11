
import streamlit as st
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
HISTORY_PATH = BASE_DIR / "reports" / "prediction_history.csv"
CSS_PATH = BASE_DIR / "assets" / "style.css"

st.set_page_config(
    page_title="Prediction History | TicketAI",
    page_icon="🕘",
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
    st.success("History Module Connected")

# Heading
st.markdown(
    '<div class="dashboard-title">Prediction History 🕘</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Review and manage your previous AI predictions.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# Load history
if HISTORY_PATH.exists():
    try:
        history_df = pd.read_csv(HISTORY_PATH)
    except pd.errors.EmptyDataError:
        history_df = pd.DataFrame()
else:
    history_df = pd.DataFrame()

# Support older records
if not history_df.empty and "Urgency" not in history_df.columns:
    history_df["Urgency"] = "Not recorded"

# Metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Predictions", len(history_df))

with col2:
    if not history_df.empty and "Confidence" in history_df.columns:
        avg = pd.to_numeric(
            history_df["Confidence"], errors="coerce"
        ).mean()
        st.metric(
            "Average Confidence",
            f"{avg:.2f}%" if pd.notna(avg) else "N/A"
        )
    else:
        st.metric("Average Confidence", "0%")

with col3:
    if not history_df.empty and "Urgency" in history_df.columns:
        high_count = (
            history_df["Urgency"] == "High"
        ).sum()
        st.metric("High Urgency Tickets", int(high_count))
    else:
        st.metric("High Urgency Tickets", 0)

st.divider()

# Search
st.subheader("🔍 Search Predictions")

if not history_df.empty:

    filtered_df = history_df.copy()

    search = st.text_input(
        "Search description or category",
        placeholder="Enter keyword..."
    )

    if search:
        description_match = (
            filtered_df["Ticket Description"]
            .astype(str)
            .str.contains(search, case=False, na=False)
            if "Ticket Description" in filtered_df.columns
            else False
        )

        category_match = (
            filtered_df["Predicted Category"]
            .astype(str)
            .str.contains(search, case=False, na=False)
            if "Predicted Category" in filtered_df.columns
            else False
        )

        filtered_df = filtered_df[
            description_match | category_match
        ]

    # Category filter
    if "Predicted Category" in filtered_df.columns:
        categories = sorted(
            filtered_df["Predicted Category"]
            .dropna().unique().tolist()
        )

        category = st.selectbox(
            "Filter by category",
            ["All Categories"] + categories
        )

        if category != "All Categories":
            filtered_df = filtered_df[
                filtered_df["Predicted Category"] == category
            ]

    # Urgency filter
    if "Urgency" in filtered_df.columns:
        urgencies = ["All Urgency Levels", "High", "Medium", "Low"]

        selected_urgency = st.selectbox(
            "Filter by urgency",
            urgencies
        )

        if selected_urgency != "All Urgency Levels":
            filtered_df = filtered_df[
                filtered_df["Urgency"] == selected_urgency
            ]

    # Display records
    st.divider()
    st.subheader("📋 Prediction Records")

    if filtered_df.empty:
        st.info("No matching records found.")
    else:
        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Prediction History",
            data=csv_data,
            file_name="prediction_history.csv",
            mime="text/csv"
        )

else:
    st.info("No prediction records available yet.")

st.divider()

# Clear history
st.subheader("⚙️ Manage History")

if not history_df.empty:

    st.warning("This permanently deletes all prediction records.")

    confirm = st.checkbox(
        "I confirm that I want to delete all records.",
        key="confirm_clear_history"
    )

    if st.button(
        "🗑️ Clear All History",
        disabled=not confirm,
        use_container_width=True
    ):
        try:
            HISTORY_PATH.unlink(missing_ok=True)
            st.session_state.pop("confirm_clear_history", None)
            st.success("Prediction history cleared!")
            st.rerun()

        except OSError as error:
            st.error(f"Unable to clear history: {error}")

else:
    st.success("Prediction history is empty.")

st.divider()
st.caption("TicketAI | Prediction Management")
