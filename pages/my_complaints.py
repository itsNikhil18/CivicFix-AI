import textwrap
import streamlit as st
import json

from utils.database import get_admin_supabase_client

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Track Complaint | CivicFix AI",
    page_icon="🔎",
    layout="wide"
)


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
    max-width: 1450px;
}

h1, h2, h3, h4 {
    color: #3C4044 !important;
    font-weight: 700 !important;
}

p, label {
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

/* SIDEBAR BRAND */

[data-testid="stSidebar"] .stMarkdown h1 {
    color: #FFFFFF !important;
}

/* HERO */

.tracking-hero {
    background: linear-gradient(120deg, #3C4044, #55595D);
    border-left: 7px solid #FD7B41;
    border-radius: 16px;
    padding: 38px;
    margin-bottom: 28px;
    box-shadow: 0 6px 20px rgba(60,64,68,0.10);
}

.tracking-hero h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    margin-bottom: 12px;
}

.tracking-hero p {
    color: #EDBF9B !important;
    font-size: 16px;
}

.hero-tag {
    color: #EDBF9B;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 15px;
}

/* TRACKING FORM */

div[data-testid="stForm"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 14px;
    padding: 25px;
    box-shadow: 0 4px 15px rgba(60,64,68,0.05);
}

/* INPUT FIELDS */

.stTextInput input {
    background-color: #FFFFFF !important;
    color: #3C4044 !important;
    border: 1px solid #D5D0CC !important;
    border-radius: 9px !important;
    min-height: 45px;
}

.stTextInput input::placeholder {
    color: #888888 !important;
}

.stTextInput label {
    color: #3C4044 !important;
    font-weight: 600 !important;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
    border: 1px solid #FD7B41 !important;
    border-radius: 9px !important;
    min-height: 46px;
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

/* INFORMATION CARDS */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 4px 12px rgba(60,64,68,0.04);
}

[data-testid="stMetricLabel"] {
    color: #686868 !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #FD7B41 !important;
    font-weight: 800 !important;
}

/* DETAILS */

[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 10px;
}

/* SECTION TAG */

.section-label {
    color: #FD7B41;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

/* STATUS CARD */

.status-card {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-left: 5px solid #FD7B41;
    border-radius: 12px;
    padding: 22px;
    margin: 15px 0;
}

/* FOOTER */

.custom-footer {
    background-color: #3C4044;
    border-top: 4px solid #FD7B41;
    border-radius: 12px;
    padding: 25px;
    text-align: center;
    margin-top: 35px;
    color: #FFFFFF;
    font-size: 13px;
}

.custom-footer strong {
    color: #EDBF9B;
}

/* RESPONSIVE */

@media(max-width: 768px) {
    .main .block-container {
        padding: 1rem;
    }

    .tracking-hero {
        padding: 24px;
    }

    .tracking-hero h1 {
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
    st.caption("Developed by Nicksss")


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.html("""
<div style="
    background: linear-gradient(120deg, #3C4044, #55595D);
    border-left: 7px solid #FD7B41;
    border-radius: 18px;
    padding: 45px;
    margin: 25px 0;
    color: #FFFFFF;
    box-shadow: 0 12px 30px rgba(0,0,0,0.10);
">
    <div style="
        color: #EDBF9B;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 25px;
    ">
        CITIZEN SERVICES • COMPLAINT TRACKING
    </div>

    <h1 style="
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-size: 38px;
    font-weight: 800;
    margin-top: 20px;
    margin-bottom: 20px;
">
    🔎 Track Your Complaint
</h1>

    <p style="
        color:#F4F4F4;
        font-size:17px;
        line-height:1.8;
    ">
        Stay informed about your civic complaint.
        Check its current status, assigned department
        and intelligence analysis in one place.
    </p>

    <p style="
        color:#EDBF9B;
        font-size:14px;
        font-weight:700;
        margin-top:25px;
    ">
        Designed & Developed by Nicksss
    </p>
</div>
""")


# --------------------------------------------------
# TRACKING FORM
# --------------------------------------------------

st.markdown("""
<div class="section-label">COMPLAINT VERIFICATION</div>
<h2>Find Your Complaint</h2>
<p>Enter the details used when submitting your complaint.</p>
""", unsafe_allow_html=True)

with st.form("track_complaint_form"):

    complaint_id = st.text_input(
        "Complaint ID",
        placeholder="Example: CFA-12345678"
    )

    citizen_email = st.text_input(
        "Registered Email Address",
        placeholder="Enter the email used during submission"
    )

    search_button = st.form_submit_button(
        "🔎 Track My Complaint",
        use_container_width=True
    )


# --------------------------------------------------
# TRACKING PROCESS
# --------------------------------------------------

if search_button:

    if not complaint_id.strip() or not citizen_email.strip():

        st.warning(
            "Please enter both your Complaint ID and registered email address."
        )

    else:

        try:

            with st.spinner("Verifying your complaint..."):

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
                    .limit(1)
                    .execute()
                )

            if response.data:

                complaint = response.data[0]

                st.success("Complaint verified successfully!")

                # ------------------------------------------
                # COMPLAINT OVERVIEW
                # ------------------------------------------

                st.markdown("""
                <div class="section-label">COMPLAINT OVERVIEW</div>
                <h2>📋 Complaint Information</h2>
                """, unsafe_allow_html=True)

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("**Complaint ID**")
                    st.code(complaint.get("complaint_id", "N/A"))

                    st.write("**Complaint Title**")
                    st.write(complaint.get("title", "N/A"))

                    st.write("**Category**")
                    st.write(complaint.get("category", "N/A"))

                    st.write("**City**")
                    st.write(complaint.get("city", "N/A"))

                with col2:

                    st.write("**Exact Location**")
                    st.write(complaint.get("location", "N/A"))

                    st.write("**Assigned Department**")
                    st.write(
                        complaint.get("department") or "Unassigned"
                    )

                    st.write("**Submitted On**")
                    st.write(complaint.get("created_at", "N/A"))

                    st.write("**Complaint Description**")
                    st.write(complaint.get("description", "N/A"))

                st.divider()

                # ------------------------------------------
                # STATUS TRACKING
                # ------------------------------------------

                st.markdown("""
                <div class="section-label">LIVE COMPLAINT PROGRESS</div>
                <h2>📌 Current Status</h2>
                """, unsafe_allow_html=True)

                status = complaint.get("status", "Pending")

                status_information = {
                    "Pending": {
                        "icon": "⏳",
                        "message": "Your complaint has been received and is awaiting action.",
                        "progress": 0.25
                    },
                    "In Progress": {
                        "icon": "🔄",
                        "message": "The responsible department is working on your complaint.",
                        "progress": 0.60
                    },
                    "Resolved": {
                        "icon": "✅",
                        "message": "Your complaint has been marked as resolved.",
                        "progress": 1.0
                    },
                    "Rejected": {
                        "icon": "❌",
                        "message": "Your complaint has been rejected. Please contact the relevant authority for clarification.",
                        "progress": 0.0
                    }
                }

                status_data = status_information.get(
                    status,
                    {
                        "icon": "ℹ️",
                        "message": "Please contact the responsible department for an update.",
                        "progress": 0.0
                    }
                )

                st.markdown(f"""
                <div class="status-card">
                    <div style="font-size:13px;color:#777;font-weight:700;">
                        CURRENT COMPLAINT STATUS
                    </div>
                    <div style="font-size:27px;font-weight:800;color:#FD7B41;margin-top:8px;">
                        {status_data["icon"]} {status}
                    </div>
                    <div style="color:#3C4044;margin-top:8px;">
                        {status_data["message"]}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if status != "Rejected":
                    st.progress(status_data["progress"])

                # ------------------------------------------
                # PRIORITY AND DEPARTMENT
                # ------------------------------------------

                st.markdown("### Complaint Classification")

                priority_col, department_col = st.columns(2)

                with priority_col:

                    st.metric(
                        "🚨 Complaint Priority",
                        complaint.get("priority", "Medium")
                    )

                with department_col:

                    st.metric(
                        "🏢 Responsible Department",
                        complaint.get("department") or "Unassigned"
                    )

                st.divider()

                # ------------------------------------------
                # INTELLIGENCE ANALYSIS
                # ------------------------------------------

                ai_analysis = complaint.get("ai_analysis")

                if ai_analysis:

                    st.markdown("""
                    <div class="section-label">INTELLIGENCE REPORT</div>
                    <h2>🤖 CivicFix AI Analysis</h2>
                    """, unsafe_allow_html=True)

                    try:

                        if isinstance(ai_analysis, str):
                            analysis = json.loads(ai_analysis)
                        else:
                            analysis = ai_analysis

                        if isinstance(analysis, dict):

                            analysis_col1, analysis_col2 = st.columns(2)

                            with analysis_col1:

                                st.write("**Detected Issue**")
                                st.write(
                                    analysis.get("detected_issue", "N/A")
                                )

                                st.write("**Risk Level**")
                                st.write(
                                    analysis.get("risk_level", "N/A")
                                )

                                st.write("**Citizen Sentiment**")
                                st.write(
                                    analysis.get("sentiment", "N/A")
                                )

                            with analysis_col2:

                                st.write("**Recommended Action**")
                                st.write(
                                    analysis.get("recommended_action", "N/A")
                                )

                                st.write("**Complaint Summary**")
                                st.write(
                                    analysis.get("ai_summary", "N/A")
                                )

                        else:

                            st.write(analysis)

                    except (ValueError, TypeError):

                        st.warning("Complaint analysis is unavailable.")

                    st.caption(
                        "Powered by CivicFix AI Rule-Based Intelligence Engine."
                    )

                else:

                    st.info("No intelligence analysis is available for this complaint.")

                # ------------------------------------------
                # COMPLETION MESSAGE
                # ------------------------------------------

                st.divider()

                if status == "Resolved":

                    st.success(
                        "Your complaint has been resolved. Thank you for helping improve your city!"
                    )

                else:

                    st.info(
                        "Keep your Complaint ID safe. You can revisit this page to check for future status updates."
                    )

            else:

                st.error(
                    "Complaint not found or the registered email address does not match."
                )

        except Exception as e:

            st.error(f"Unable to retrieve complaint: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.html("""
<div style="
    background:#3C4044;
    border-top:5px solid #FD7B41;
    border-radius:14px;
    padding:30px;
    margin-top:45px;
    text-align:center;
    color:#FFFFFF;
">
    <h3 style="color:#EDBF9B;">
        🏙️ CivicFix AI
    </h3>

    <p style="color:#FFFFFF;">
        AI-Powered Public Grievance Management System
    </p>

    <p style="color:#EDBF9B; font-weight:700;">
        Designed and Developed by Nicksss
    </p>

    <p style="color:#FFFFFF; font-size:13px;">
        © 2026 Nicksss. All Rights Reserved.
    </p>
</div>
""")