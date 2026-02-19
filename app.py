import streamlit as st
import pandas as pd
import os

from salesforce import SalesforceConnector
from feature_loader import load_features_for_org
from llm_engine import generate_ai_recommendations
from main import evaluate_capability

st.set_page_config(page_title="SF Cloud Intelligence", layout="wide")

st.title("☁️ SF Cloud Intelligence Dashboard")

# Run Analysis Button
if st.button("Run Salesforce Analysis"):

    with st.spinner("Connecting to Salesforce..."):
        sf = SalesforceConnector()
        metadata = sf.fetch_metadata()

    org_type = metadata.get("org_type", "Developer")
    st.success(f"Detected Org Type: {org_type}")

    capabilities = load_features_for_org(org_type)

    rows = []
    used_count = 0

    # ---- FIXED EVALUATION LOOP ----
    for cap in capabilities:

        # If your capabilities list is dict:
        if isinstance(cap, dict):
            cap_name = cap["Capability Name"]
        else:
            cap_name = cap  # if it's plain string

        status = evaluate_capability(cap_name, metadata)

        if status == "YES":
            used_count += 1

        rows.append({
            "Capability Name": cap_name,
            "Status": "✅ Used" if status == "YES" else "❌ Not Used",
            "Enabled": status   # 🔥 important for LLM
        })

    df = pd.DataFrame(rows)

    total = len(rows)
    unused = total - used_count
    adoption_score = int((used_count / total) * 100) if total > 0 else 0

    total_users = metadata.get("total_users", 0)
    active_users = metadata.get("active_users", 0)
    inactive_users = total_users - active_users

    active_ratio = int((active_users / total_users) * 100) if total_users > 0 else 0

    # KPI Section
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Features", total)
    col2.metric("Features Used", used_count)
    col3.metric("Unused Gaps", unused)
    col4.metric("Adoption Score", f"{adoption_score}%")

    st.progress(adoption_score / 100)

    st.subheader("📊 Feature Utilization")
    st.dataframe(df[["Capability Name", "Status"]], use_container_width=True)

    st.subheader("👥 User Utilization Overview")

    u1, u2, u3 = st.columns(3)

    u1.metric("Total Users", total_users)
    u2.metric("Active Users", active_users)
    u3.metric("Active %", f"{active_ratio}%")

    st.progress(active_ratio / 100)

    # ---- AI Report ----
    st.subheader("Recommendations")

    with st.spinner("Generating AI Insights..."):

        # 🔥 Send STRICT structured data to LLM
        capability_results = {
            row["Capability Name"]: row["Enabled"]
            for row in rows
        }

        ai_report = generate_ai_recommendations(capability_results)

    st.markdown(ai_report)


# import streamlit as st
# from main import run_analysis

# st.set_page_config(
#     page_title="Salesforce Service Cloud Intelligence",
#     layout="wide"
# )

# st.title("☁️ Salesforce Service Cloud Intelligence Platform")

# st.markdown("Analyze your org and get AI-driven productivity improvements.")

# if st.button("Run Analysis"):

#     with st.spinner("Connecting to Salesforce and analyzing..."):
#         result = run_analysis()

#     st.success("Analysis Completed!")

#     # Org Info
#     st.subheader("📌 Org Information")
#     col1, col2, col3 = st.columns(3)

#     col1.metric("Org Type", result["org_type"])
#     col2.metric("Total Users", result["total_users"])
#     col3.metric("Active Users", result["active_users"])

#     # Capability Table
#     st.subheader("📊 Feature Usage")

#     st.dataframe(result["capability_results"])

#     # Download Excel
#     with open(result["excel_path"], "rb") as file:
#         st.download_button(
#             label="Download Excel Report",
#             data=file,
#             file_name="Service_Cloud_Report.xlsx"
#         )

#     # AI Report
#     st.subheader("🤖 AI Productivity Recommendations")

#     st.markdown(result["ai_report"])
