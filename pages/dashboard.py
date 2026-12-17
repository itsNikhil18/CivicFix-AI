import streamlit as st
import pandas as pd
import os
import hmac

from dotenv import load_dotenv

from utils.database import (
    get_all_complaints,
    update_complaint_status,
    get_admin_supabase_client,
    get_complaint_image_url
)

st.set_page_config(
    page_title="Admin Dashboard | CivicFix AI",
    page_icon="📊",
    layout="wide"
)
# Load environment variables
load_dotenv()

ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

# Admin Authentication
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if not ADMIN_PASSWORD:
    st.error("Admin password is not configured in .env")
    st.stop()

if not st.session_state.admin_logged_in:

    st.title("🔐 CivicFix AI Admin Login")

    with st.form("admin_login_form"):

        password = st.text_input(
            "Enter Admin Password",
            type="password"
        )

        login = st.form_submit_button("Login")

        if login:
            if hmac.compare_digest(password, ADMIN_PASSWORD):
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("Incorrect password!")

    st.stop()

# Logout button
if st.sidebar.button("Logout"):
    st.session_state.admin_logged_in = False
    st.rerun()
st.title("📊 CivicFix AI – Admin Dashboard")
st.write("Monitor, analyse and manage public grievances.")
st.divider()


# 1. FETCH COMPLAINTS
try:
    complaints = get_all_complaints()
    df = pd.DataFrame(complaints)

except Exception as e:
    st.error(f"Database error: {e}")
    st.stop()


if df.empty:
    st.info("No complaints have been submitted yet.")

else:

    # 2. DATA PREPARATION
    df["department"] = df["department"].fillna("Unassigned")
    df["priority"] = df["priority"].fillna("Medium")
    df["status"] = df["status"].fillna("Pending")

    df["created_at"] = pd.to_datetime(
        df["created_at"], errors="coerce", utc=True
    )

    current_time = pd.Timestamp.now(tz="UTC")

    df["days_open"] = (
        current_time - df["created_at"]
    ).dt.total_seconds() / 86400

    df["overdue"] = (
        (df["days_open"] > 3) &
        (~df["status"].isin(["Resolved", "Rejected"]))
    )

    # 3. DASHBOARD METRICS
    total = len(df)
    pending = len(df[df["status"] == "Pending"])
    in_progress = len(df[df["status"] == "In Progress"])
    resolved = len(df[df["status"] == "Resolved"])
    urgent = len(df[df["priority"].isin(["High", "Critical"])])
    overdue = int(df["overdue"].sum())

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Complaints", total)
    col2.metric("Pending", pending)
    col3.metric("In Progress", in_progress)
    col4.metric("Resolved", resolved)
    col5.metric("Overdue", overdue)

    st.metric("High / Critical Complaints", urgent)

    st.divider()

    # 4. ANALYTICS
    st.subheader("📈 Complaint Analytics")

    chart1, chart2 = st.columns(2)

    with chart1:
        st.write("Priority Distribution")
        st.bar_chart(df["priority"].value_counts())

    with chart2:
        st.write("Department-wise Complaints")
        st.bar_chart(df["department"].value_counts())

    st.divider()

    # 5. SEARCH AND FILTER
    st.subheader("🔎 Search and Filter Complaints")

    search_col, priority_col = st.columns(2)

    with search_col:
        search = st.text_input(
            "Search by Complaint ID, Title or City"
        )

    with priority_col:
        priority_filter = st.selectbox(
            "Filter by Priority",
            ["All", "Critical", "High", "Medium", "Low"]
        )

    department_filter = st.selectbox(
        "Filter by Department",
        ["All"] + sorted(df["department"].unique().tolist())
    )

    status_filter = st.selectbox(
        "Filter by Status",
        ["All", "Pending", "In Progress", "Resolved", "Rejected"]
    )

    filtered_df = df.copy()

    if search:
        search_mask = (
            filtered_df["complaint_id"].astype(str).str.contains(
                search, case=False, na=False
            )
            | filtered_df["title"].astype(str).str.contains(
                search, case=False, na=False
            )
            | filtered_df["city"].astype(str).str.contains(
                search, case=False, na=False
            )
        )
        filtered_df = filtered_df[search_mask]

    if priority_filter != "All":
        filtered_df = filtered_df[
            filtered_df["priority"] == priority_filter
        ]

    if department_filter != "All":
        filtered_df = filtered_df[
            filtered_df["department"] == department_filter
        ]

    if status_filter != "All":
        filtered_df = filtered_df[
            filtered_df["status"] == status_filter
        ]

    # 6. COMPLAINT TABLE
    st.subheader("📋 Complaint Records")

    display_columns = [
        "complaint_id",
        "title",
        "category",
        "city",
        "priority",
        "department",
        "status",
        "created_at",
        "overdue"
    ]

    available_columns = [
        col for col in display_columns if col in filtered_df.columns
    ]

    st.dataframe(
        filtered_df[available_columns],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Showing {len(filtered_df)} of {total} complaints."
    )

    st.divider()

    # 7. COMPLAINT DETAILS
    st.subheader("🔍 View Complaint Details")

    if not filtered_df.empty:

        selected_id = st.selectbox(
            "Select Complaint",
            filtered_df["complaint_id"].tolist()
        )

        selected_complaint = filtered_df[
            filtered_df["complaint_id"] == selected_id
        ].iloc[0]

        with st.expander("View Full Complaint", expanded=True):

            st.write("**Complaint ID:**", selected_complaint["complaint_id"])
            st.write("**Title:**", selected_complaint["title"])
            st.write("**Category:**", selected_complaint["category"])
            st.write("**City:**", selected_complaint["city"])
            st.write("**Location:**", selected_complaint["location"])
            st.write("**Description:**", selected_complaint["description"])
            st.write("**Priority:**", selected_complaint["priority"])
            st.write("**Department:**", selected_complaint["department"])
            st.write("**Status:**", selected_complaint["status"])

            image_path = selected_complaint.get("image_url")
            if image_path:
                st.write("**Complaint Image:**")
                try:
                    image_url = get_complaint_image_url(image_path)
                    st.image(image_url, caption="Complaint Evidence")
                except Exception:
                    st.warning("Unable to load complaint image.")

            if selected_complaint.get("ai_analysis"):
                st.write("**AI Analysis:**")
                st.code(
                    str(selected_complaint["ai_analysis"]),
                    language="json"
                )

    st.divider()

    # 8. UPDATE COMPLAINT STATUS
    st.subheader("✏️ Update Complaint Status")

    complaint_ids = df["complaint_id"].tolist()

    with st.form("status_update_form"):

        status_id = st.selectbox(
            "Select Complaint ID",
            complaint_ids,
            key="status_id"
        )

        new_status = st.selectbox(
            "Select New Status",
            ["Pending", "In Progress", "Resolved", "Rejected"]
        )

        update_status = st.form_submit_button("Update Status")

        if update_status:
            try:
                update_complaint_status(status_id, new_status)
                st.success("Complaint status updated successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Unable to update status: {e}")

    st.divider()

    # 9. ASSIGN DEPARTMENT
    st.subheader("🏢 Assign Complaint Department")

    departments = [
        "Public Works Department",
        "Sanitation Department",
        "Water Supply Department",
        "Electrical Department",
        "Drainage Department",
        "Municipal Corporation"
    ]

    with st.form("department_update_form"):

        department_id = st.selectbox(
            "Select Complaint ID",
            complaint_ids,
            key="department_id"
        )

        new_department = st.selectbox(
            "Assign Department",
            departments
        )

        assign_department = st.form_submit_button(
            "Assign Department"
        )

        if assign_department:
            try:
                supabase = get_admin_supabase_client()

                supabase.table("complaints").update({
                    "department": new_department
                }).eq(
                    "complaint_id", department_id
                ).execute()

                st.success("Department assigned successfully!")
                st.rerun()

            except Exception as e:
                st.error(f"Department assignment failed: {e}")


st.divider()
st.caption("CivicFix AI | Admin Dashboard")