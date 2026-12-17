import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CivicFix AI | Smart Grievance Management",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CALCITE DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>

/* GLOBAL THEME */

.stApp {
    background-color: #F7F5F2;
    color: #3C4044;
}

[data-testid="stAppViewContainer"] {
    background-color: #F7F5F2;
}

.main .block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1450px;
}

/* TYPOGRAPHY */

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

h1, h2, h3, h4 {
    color: #3C4044 !important;
    font-weight: 700 !important;
}

p, label, li, .stMarkdown {
    color: #3C4044;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #3C4044;
    border-right: 1px solid #55595D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] h1 {
    font-size: 25px;
    font-weight: 800;
}

[data-testid="stSidebar"] .stCaption {
    color: #EDBF9B !important;
}

[data-testid="stSidebar"] hr {
    border-color: #666A6E;
}

/* SIDEBAR NAVIGATION */

[data-testid="stSidebar"] a {
    border-radius: 8px;
    transition: background-color 0.2s ease;
}

[data-testid="stSidebar"] a:hover {
    background-color: #FD7B41;
}

/* HERO SECTION */

.hero {
    background: linear-gradient(120deg, #3C4044 0%, #55595D 100%);
    padding: 48px 45px;
    border-radius: 18px;
    margin-bottom: 30px;
    border-left: 7px solid #FD7B41;
    box-shadow: 0 8px 25px rgba(60, 64, 68, 0.12);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 43px;
    margin-bottom: 10px;
}

.hero p {
    color: #EDBF9B !important;
    font-size: 17px;
    margin-bottom: 5px;
}

.hero-tag {
    display: inline-block;
    background-color: rgba(253, 123, 65, 0.18);
    color: #EDBF9B;
    padding: 7px 14px;
    border-radius: 20px;
    font-size: 13px;
    margin-bottom: 18px;
}

/* BUTTONS */

.stButton > button,
.stLinkButton > a {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
    border: 1px solid #FD7B41 !important;
    border-radius: 9px !important;
    min-height: 45px;
    font-weight: 700 !important;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stLinkButton > a:hover {
    background-color: #E96832 !important;
    border-color: #E96832 !important;
    color: #FFFFFF !important;
    transform: translateY(-2px);
    box-shadow: 0 5px 14px rgba(253, 123, 65, 0.25);
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #3C4044 !important;
    border: 1px solid #D5D0CC !important;
    border-radius: 8px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #888888 !important;
    opacity: 1;
}

.stSelectbox div[data-baseweb="select"] > div,
.stMultiSelect div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #3C4044 !important;
    border-radius: 8px !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label {
    color: #3C4044 !important;
    font-weight: 600 !important;
}

/* CARDS */

.feature-card {
    background-color: #FFFFFF;
    border: 1px solid #E8E2DC;
    border-radius: 15px;
    padding: 25px;
    min-height: 185px;
    box-shadow: 0 4px 15px rgba(60, 64, 68, 0.05);
    transition: all 0.25s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
    border-color: #FD7B41;
    box-shadow: 0 8px 22px rgba(60, 64, 68, 0.10);
}

.feature-icon {
    font-size: 32px;
    margin-bottom: 12px;
}

.feature-card h3 {
    color: #3C4044;
    font-size: 20px;
}

.feature-card p {
    color: #686868;
    font-size: 14px;
    line-height: 1.6;
}

/* METRICS */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border: 1px solid #E8E2DC;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(60, 64, 68, 0.05);
}

[data-testid="stMetricValue"] {
    color: #FD7B41 !important;
    font-weight: 800;
}

[data-testid="stMetricLabel"] {
    color: #3C4044 !important;
    font-weight: 600;
}

/* DIVIDERS */

hr {
    border-color: #DDD CDB;
    opacity: 0.8;
}

/* FOOTER */

.custom-footer {
    text-align: center;
    padding: 25px 10px;
    margin-top: 35px;
    border-top: 1px solid #DDD CDB;
    color: #686868;
    font-size: 13px;
}

.custom-footer strong {
    color: #FD7B41;
}

/* RESPONSIVE */

@media (max-width: 768px) {
    .main .block-container {
        padding: 1rem;
    }

    .hero {
        padding: 28px 22px;
    }

    .hero h1 {
        font-size: 30px;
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

    st.markdown("### Our Mission")

    st.write(
        "Making cities smarter through technology, "
        "automation and efficient public grievance management."
    )

    st.divider()

    st.caption("CALCITE DESIGN SYSTEM")
    st.caption("Developed by Nikhil P")


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

# HERO SECTION

st.markdown(
    """
    <div class="hero">
        <div class="hero-tag">SMART CITY • DIGITAL GOVERNANCE</div>
        <h1>🏙️ CivicFix AI</h1>
        <p style="font-size:22px; color:white !important;">
            Smarter Cities. Faster Solutions.
        </p>
        <p>
            A digital platform designed to simplify public grievance reporting,
            automate complaint analysis and improve civic issue management.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# WELCOME SECTION
# --------------------------------------------------

st.markdown("## Welcome to CivicFix AI")

st.write(
    "Report public infrastructure problems, track your complaints "
    "and contribute towards building cleaner, safer and smarter cities."
)

st.divider()


# --------------------------------------------------
# QUICK ACTIONS
# --------------------------------------------------

st.markdown("## Get Started")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📝</div>
        <h3>Report a Civic Issue</h3>
        <p>
            Submit complaints about potholes, garbage, water leakage,
            streetlights and other public infrastructure problems.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Submit a Complaint", use_container_width=True):
        st.switch_page("pages/submit_complaint.py")


with col2:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <h3>Manage Complaints</h3>
        <p>
            Monitor complaints, analyse priorities, assign departments
            and manage grievance resolution.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Admin Dashboard", use_container_width=True):
        st.switch_page("pages/dashboard.py")


# --------------------------------------------------
# HOW IT WORKS
# --------------------------------------------------

st.divider()

st.markdown("## How CivicFix AI Works")

st.write(
    "A streamlined process that connects citizens, automated analysis "
    "and complaint management."
)

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📸</div>
        <h3>01. Report</h3>
        <p>
            Citizens submit civic complaints with descriptions,
            locations and supporting images.
        </p>
    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <h3>02. Analyse</h3>
        <p>
            The rule-based intelligence engine identifies issues,
            priorities, risks and responsible departments.
        </p>
    </div>
    """, unsafe_allow_html=True)


with col3:

    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚡</div>
        <h3>03. Automate</h3>
        <p>
            Automated notifications and escalation workflows
            help improve complaint follow-ups.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# PLATFORM FEATURES
# --------------------------------------------------

st.divider()

st.markdown("## Platform Features")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("### 📍")
    st.markdown("**Location-based reporting**")
    st.caption("Capture the location of civic issues.")

with col2:
    st.markdown("### 🎯")
    st.markdown("**Priority detection**")
    st.caption("Identify complaints requiring attention.")

with col3:
    st.markdown("### 📧")
    st.markdown("**Email automation**")
    st.caption("Automated complaint notifications.")

with col4:
    st.markdown("### 🔍")
    st.markdown("**Complaint tracking**")
    st.caption("Track complaint progress and status.")


# --------------------------------------------------
# FOOTER AND COPYRIGHT
# --------------------------------------------------

# --------------------------------------------------
# FOOTER AND COPYRIGHT
# --------------------------------------------------

st.markdown(
    """
    <div class="custom-footer">
        <strong>🏙️ CivicFix AI</strong><br>
        AI-Powered Public Grievance Management System<br>
        Designed and Developed by <strong>Nickssss</strong><br>
        © 2026 Nicksss. All Rights Reserved.
    </div>
    """,
    unsafe_allow_html=True
)