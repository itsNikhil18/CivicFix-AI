import streamlit as st
import json

from utils.database import get_admin_supabase_client

st.set_page_config(
    page_title="My Complaints | CivicFix AI",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Track My Complaint")

st.write(
    "Enter your Complaint ID and registered email address "
    "to securely check your complaint."
)

st.divider()

with st.form("track_complaint_form"):

    complaint_id = st.text_input(
        "Complaint ID",
        placeholder="CFA-12345678"
    )

    citizen_email = st.text_input(
        "Registered Email Address"
    )

    search_button = st.form_submit_button(
        "🔎 Track Complaint",
        use_container_width=True
    )


if search_button:

    if not complaint_id.strip() or not citizen_email.strip():

        st.warning("Please enter both Complaint ID and email address.")

    else:

        try:

            supabase = get_admin_supabase_client()

            response = (
                supabase.table("complaints")
                .select("*")
                .eq(
                    "complaint_id",
                    complaint_id.strip().upper()
                )
                .eq(
                    "citizen_email",
                    citizen_email.strip().lower()
                )
                .execute()
            )

            if response.data:

                complaint = response.data[0]

                st.success("Complaint verified successfully!")

                st.subheader("📋 Complaint Details")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Complaint ID:**", complaint["complaint_id"])
                    st.write("**Title:**", complaint["title"])
                    st.write("**Category:**", complaint["category"])
                    st.write("**City:**", complaint["city"])

                with col2:
                    st.write("**Location:**", complaint["location"])
                    st.write(
                        "**Department:**",
                        complaint.get("department") or "Unassigned"
                    )
                    st.write("**Submitted:**", complaint["created_at"])

                st.divider()

                st.subheader("📌 Complaint Status")

                status = complaint["status"]

                if status == "Resolved":
                    st.success(f"✅ {status}")

                elif status == "In Progress":
                    st.info(f"🔄 {status}")

                elif status == "Rejected":
                    st.error(f"❌ {status}")

                else:
                    st.warning(f"⏳ {status}")

                st.metric(
                    "Priority",
                    complaint.get("priority", "Medium")
                )

                if complaint.get("ai_analysis"):

                    st.divider()
                    st.subheader("🤖 CivicFix AI Analysis")

                    try:
                        analysis = json.loads(
                            complaint["ai_analysis"]
                        )

                        st.write(
                            "**Detected Issue:**",
                            analysis.get("detected_issue", "N/A")
                        )

                        st.write(
                            "**Risk Level:**",
                            analysis.get("risk_level", "N/A")
                        )

                        st.write(
                            "**Sentiment:**",
                            analysis.get("sentiment", "N/A")
                        )

                        st.write(
                            "**Recommended Action:**",
                            analysis.get("recommended_action", "N/A")
                        )

                        st.write(
                            "**AI Summary:**",
                            analysis.get("ai_summary", "N/A")
                        )

                    except (ValueError, TypeError):
                        st.warning("AI analysis is unavailable.")

            else:

                st.error(
                    "Complaint not found or the email address does not match."
                )

        except Exception as e:

            st.error(f"Unable to retrieve complaint: {e}")


st.divider()

st.caption("CivicFix AI | AI-Powered Public Grievance Management")