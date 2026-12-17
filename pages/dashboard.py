import streamlit as st
import pandas as pd
import os
import hmac
import json

from dotenv import load_dotenv

from utils.database import (
    get_all_complaints,
    update_complaint_status,
    get_admin_supabase_client,
    get_complaint_image_url
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Admin Dashboard | CivicFix AI",
    page_icon="📊",
    layout="wide"
)

load_dotenv()
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


# --------------------------------------------------
# CALCITE DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>

/* GLOBAL */

.stApp {
    background-color: #F7F5F2;
    color: #3C4044;
}

.main .block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1500px;
}

h1, h2, h3, h4 {
    color: #3C4044 !important;
    font-weight: 700 !important;
}

p, label, li {
    color: #3C4044;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #3C4044;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] a {
    border-radius: 8px !important;
    transition: all 0.25s ease !important;
}

[data-testid="stSidebar"] a:hover {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] a[aria-current="page"] {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] hr {
    border-color: #666A6E;
}

/* SIDEBAR BUTTON */

[data-testid="stSidebar"] .stButton button {
    background-color: #FD7B41 !important;
    color: white !important;
    border: none !important;
}

/* HERO */

.dashboard-hero {
    background: linear-gradient(120deg, #3C4044, #55595D);
    border-left: 7px solid #FD7B41;
    border-radius: 16px;
    padding: 35px;
    margin-bottom: 25px;
    box-shadow: 0 6px 20px rgba(60,64,68,0.10);
}

.dashboard-hero h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    margin-bottom: 10px;
}

.dashboard-hero p {
    color: #EDBF9B !important;
    font-size: 16px;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 13px;
    padding: 20px;
    box-shadow: 0 4px 15px rgba(60,64,68,0.05);
    transition: all 0.2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #FD7B41;
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: #686868 !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #FD7B41 !important;
    font-weight: 800 !important;
}

/* SECTION HEADERS */

.section-label {
    color: #FD7B41;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #3C4044 !important;
    border: 1px solid #D5D0CC !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder {
    color: #888888 !important;
}

.stTextInput label,
.stSelectbox label {
    color: #3C4044 !important;
    font-weight: 600 !important;
}

/* DROPDOWNS */

div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #3C4044 !important;
    border: 1px solid #D5D0CC !important;
    border-radius: 8px !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="menu"] * {
    color: #3C4044 !important;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
    border: 1px solid #FD7B41 !important;
    border-radius: 9px !important;
    min-height: 43px;
    font-weight: 700 !important;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #E96832 !important;
    border-color: #E96832 !important;
    color: #FFFFFF !important;
    transform: translateY(-2px);
}

/* DATAFRAME */

[data-testid="stDataFrame"] {
    border: 1px solid #E5DED8;
    border-radius: 10px;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 10px;
}

/* FORMS */

div[data-testid="stForm"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 12px;
    padding: 20px;
}

/* LOGIN CARD */

.login-card {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-left: 5px solid #FD7B41;
    border-radius: 14px;
    padding: 25px;
    margin-top: 20px;
}

/* FOOTER */

.custom-footer {
    text-align: center;
    padding: 25px;
    margin-top: 35px;
    border-top: 1px solid #DDD CDB;
    color: #777777;
    font-size: 13px;
}

.custom-footer strong {
    color: #FD7B41;
}

/* RESPONSIVE */

@media(max-width: 768px) {
    .main .block-container {
        padding: 1rem;
    }

    .dashboard-hero {
        padding: 25px;
    }

    .dashboard-hero h1 {
        font-size: 27px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 🏙️ CivicFix AI")
    st.caption("SMART GRIEVANCE MANAGEMENT")

    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="🏠 Home")
    st.page_link("pages/submit_complaint.py", label="📝 Submit Complaint")
    st.page_link("pages/dashboard.py", label="📊 Admin Dashboard")
    st.page_link("pages/my_complaints.py", label="🔎 Track Complaint")

    st.divider()

    st.caption("CALCITE DESIGN SYSTEM")
    st.caption("Developed by Nikhil P")


# --------------------------------------------------
# ADMIN AUTHENTICATION
# --------------------------------------------------

if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False

if not ADMIN_PASSWORD:
    st.error("Admin password is not configured in .env")
    st.stop()

if not st.session_state.admin_logged_in:

    st.markdown("""
    <div class="dashboard-hero">
        <h1>🔐 Administrator Login</h1>
        <p>
            Secure access to the CivicFix AI grievance management dashboard.
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("admin_login_form"):

        password = st.text_input(
            "Administrator Password",
            type="password",
            placeholder="Enter your admin password"
        )

        login = st.form_submit_button(
            "Login to Dashboard",
            use_container_width=True
        )

        if login:

            if hmac.compare_digest(password, ADMIN_PASSWORD):
                st.session_state.admin_logged_in = True
                st.rerun()

            else:
                st.error("Incorrect password. Please try again.")

    st.stop()


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------

if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state.admin_logged_in = False
    st.rerun()


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.markdown("""
<div class="dashboard-hero">
<div style="color:#EDBF9B;font-size:13px;font-weight:800;letter-spacing:2px;">
ADMINISTRATION • ANALYTICS • MANAGEMENT
</div>

<h1>📊 CivicFix AI Dashboard</h1>

<p>
Monitor civic grievances, analyse complaint priorities
and manage resolution activities from one place.
</p>

<div style="color:#EDBF9B;font-size:13px;font-weight:700;margin-top:18px;">
Designed & Developed by Nicksss
</div>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FETCH COMPLAINTS
# --------------------------------------------------

try:

    complaints = get_all_complaints()
    df = pd.DataFrame(complaints)

except Exception as e:

    st.error(f"Database error: {e}")
    st.stop()


# --------------------------------------------------
# EMPTY DATABASE
# --------------------------------------------------

if df.empty:

    st.info("No complaints have been submitted yet.")

    st.markdown("""
    <div class="custom-footer">
        <strong>CivicFix AI</strong><br>
        Designed and Developed by <strong>Nikhil P</strong><br>
        © 2026 Nikhil P. All Rights Reserved.
    </div>
    """, unsafe_allow_html=True)

    st.stop()


# --------------------------------------------------
# DATA PREPARATION
# --------------------------------------------------

df["department"] = df["department"].fillna("Unassigned")
df["priority"] = df["priority"].fillna("Medium")
df["status"] = df["status"].fillna("Pending")

df["created_at"] = pd.to_datetime(
    df["created_at"],
    errors="coerce",
    utc=True
)

current_time = pd.Timestamp.now(tz="UTC")

df["days_open"] = (
    current_time - df["created_at"]
).dt.total_seconds() / 86400

df["overdue"] = (
    (df["days_open"] > 3) &
    (~df["status"].isin(["Resolved", "Rejected"]))
)

df["days_open"] = df["days_open"].round(1)


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

total = len(df)

pending = len(
    df[df["status"] == "Pending"]
)

in_progress = len(
    df[df["status"] == "In Progress"]
)

resolved = len(
    df[df["status"] == "Resolved"]
)

urgent = len(
    df[df["priority"].isin(["High", "Critical"])]
)

overdue = int(df["overdue"].sum())


st.markdown("""
<div class="section-label">LIVE OVERVIEW</div>
<h2>Complaint Statistics</h2>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📋 Total Complaints", total)

with col2:
    st.metric("🟠 Pending", pending)

with col3:
    st.metric("🔄 In Progress", in_progress)


col4, col5, col6 = st.columns(3)

with col4:
    st.metric("✅ Resolved", resolved)

with col5:
    st.metric("🚨 High / Critical", urgent)

with col6:
    st.metric("⏰ Overdue", overdue)


st.divider()


# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------

st.markdown("""
<div class="section-label">DATA INSIGHTS</div>
<h2>📈 Complaint Analytics</h2>
""", unsafe_allow_html=True)

chart1, chart2 = st.columns(2)

with chart1:

    st.markdown("#### Priority Distribution")

    priority_data = (
        df["priority"]
        .value_counts()
        .reindex(
            ["Critical", "High", "Medium", "Low"],
            fill_value=0
        )
    )

    st.bar_chart(priority_data)


with chart2:

    st.markdown("#### Department-wise Complaints")

    department_data = df["department"].value_counts()

    st.bar_chart(department_data)


# STATUS CHART

st.markdown("#### Complaint Status Overview")

status_data = (
    df["status"]
    .value_counts()
    .reindex(
        ["Pending", "In Progress", "Resolved", "Rejected"],
        fill_value=0
    )
)

st.bar_chart(status_data)


st.divider()


# --------------------------------------------------
# SEARCH AND FILTER
# --------------------------------------------------

st.markdown("""
<div class="section-label">COMPLAINT MANAGEMENT</div>
<h2>🔎 Search and Filter</h2>
""", unsafe_allow_html=True)

search_col, priority_col = st.columns(2)

with search_col:

    search = st.text_input(
        "Search Complaint ID, Title or City",
        placeholder="Enter complaint ID, title or city..."
    )


with priority_col:

    priority_filter = st.selectbox(
        "Filter by Priority",
        ["All", "Critical", "High", "Medium", "Low"]
    )


filter_col1, filter_col2 = st.columns(2)

with filter_col1:

    department_filter = st.selectbox(
        "Filter by Department",
        ["All"] + sorted(df["department"].unique().tolist())
    )


with filter_col2:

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


# --------------------------------------------------
# COMPLAINT TABLE
# --------------------------------------------------

st.markdown("## 📋 Complaint Records")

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
    col for col in display_columns
    if col in filtered_df.columns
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


# --------------------------------------------------
# COMPLAINT DETAILS
# --------------------------------------------------

st.markdown("## 🔍 Complaint Details")

if not filtered_df.empty:

    selected_id = st.selectbox(
        "Select Complaint",
        filtered_df["complaint_id"].tolist()
    )

    selected_complaint = filtered_df[
        filtered_df["complaint_id"] == selected_id
    ].iloc[0]

    with st.expander("View Full Complaint Details", expanded=True):

        detail_col1, detail_col2 = st.columns(2)

        with detail_col1:

            st.write("**Complaint ID:**", selected_complaint["complaint_id"])
            st.write("**Title:**", selected_complaint["title"])
            st.write("**Category:**", selected_complaint["category"])
            st.write("**City:**", selected_complaint["city"])

        with detail_col2:

            st.write("**Priority:**", selected_complaint["priority"])
            st.write("**Department:**", selected_complaint["department"])
            st.write("**Status:**", selected_complaint["status"])

        st.write("**Location:**", selected_complaint["location"])
        st.write("**Description:**", selected_complaint["description"])

        image_path = selected_complaint.get("image_url")

        if image_path:

            st.write("### 📷 Complaint Image")

            try:

                image_url = get_complaint_image_url(image_path)

                st.image(
                    image_url,
                    caption="Complaint Evidence",
                    width=450
                )

            except Exception:

                st.warning("Unable to load complaint image.")


        ai_analysis = selected_complaint.get("ai_analysis")

        if ai_analysis:

            st.write("### 🤖 Intelligence Analysis")

            try:

                if isinstance(ai_analysis, str):
                    parsed_analysis = json.loads(ai_analysis)
                else:
                    parsed_analysis = ai_analysis

                if isinstance(parsed_analysis, dict):
                    for key, value in parsed_analysis.items():
                        st.write(f"**{key.replace('_', ' ').title()}:** {value}")
                else:
                    st.write(parsed_analysis)

            except (ValueError, TypeError):
                st.write(ai_analysis)

else:

    st.info("No complaints match the selected filters.")


st.divider()


# --------------------------------------------------
# UPDATE COMPLAINT STATUS
# --------------------------------------------------

st.markdown("## ✏️ Update Complaint Status")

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

    update_status = st.form_submit_button(
        "Update Complaint Status",
        use_container_width=True
    )

    if update_status:

        try:

            update_complaint_status(status_id, new_status)

            st.success("Complaint status updated successfully!")

            st.rerun()

        except Exception as e:

            st.error(f"Unable to update status: {e}")


st.divider()


# --------------------------------------------------
# ASSIGN DEPARTMENT
# --------------------------------------------------

st.markdown("## 🏢 Assign Complaint Department")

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
        "Assign Department",
        use_container_width=True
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


# --------------------------------------------------
# FOOTER
# --------------------------------------------------
# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div style="
    background-color: #3C4044;
    border-top: 4px solid #FD7B41;
    border-radius: 12px;
    padding: 25px;
    text-align: center;
    margin-top: 30px;
    color: #FFFFFF;
">
<strong style="color:#FFFFFF;">🏙️ CivicFix AI</strong><br><br>
AI-Powered Public Grievance Management System<br>
Designed and Developed by <strong style="color:#EDBF9B;">Nicksss</strong><br><br>
<span style="color:#EDBF9B;">© 2026 Nicksss. All Rights Reserved.</span>
</div>
""", unsafe_allow_html=True)