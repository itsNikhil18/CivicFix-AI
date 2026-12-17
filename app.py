import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="CivicFix AI",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F7FB;
    color: #1E293B;
}

/* Main content text */
.stApp p,
.stApp label,
.stApp li,
.stApp .stMarkdown {
    color: #334155;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #102A43 !important;
    font-weight: 700;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102A43, #247BA0);
    padding: 40px;
    border-radius: 15px;
    color: white !important;
    margin-bottom: 25px;
}

.hero h1,
.hero p {
    color: white !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Buttons */
div.stButton > button {
    width: 100%;
    border-radius: 8px;
    height: 45px;
    font-weight: 600;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #102A43 !important;
}

[data-testid="stMetricLabel"] {
    color: #475569 !important;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
st.sidebar.title("🏙️ CivicFix AI")
st.sidebar.caption("Smart Grievance Management")

st.sidebar.divider()

st.sidebar.write("Navigation")
st.sidebar.page_link("app.py", label="🏠 Home")
st.sidebar.page_link("pages/submit_complaint.py", label="📝 Submit Complaint")
st.sidebar.page_link("pages/dashboard.py", label="📊 Admin Dashboard")
st.sidebar.page_link("pages/my_complaints.py", label="📋 My Complaints")

st.sidebar.divider()
st.sidebar.info("Making cities smarter through AI.")


# Hero Section
st.markdown("""
<div class="hero">
    <h1>🏙️ CivicFix AI</h1>
    <p>Smarter Cities. Faster Solutions.</p>
    <p>AI-powered public grievance management system.</p>
</div>
""", unsafe_allow_html=True)


# Welcome
st.title("Welcome to CivicFix AI 👋")

st.write(
    "Report public infrastructure problems, "
    "track complaints and help improve your city."
)

st.divider()


# Statistics
st.subheader("Complaint Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Complaints", 0)

with col2:
    st.metric("Resolved Complaints", 0)

with col3:
    st.metric("Pending Complaints", 0)


st.divider()


# Main Actions
st.subheader("Quick Actions")

col1, col2 = st.columns(2)

with col1:
    if st.button("📝 Submit a Complaint"):
        st.switch_page("pages/submit_complaint.py")

with col2:
    if st.button("📊 View Admin Dashboard"):
        st.switch_page("pages/dashboard.py")


st.divider()

st.subheader("How CivicFix AI Works")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 📸 Report")
    st.write("Upload an image and describe your civic issue.")

with col2:
    st.markdown("### 🤖 AI Analysis")
    st.write("AI identifies the issue, priority and responsible department.")

with col3:
    st.markdown("### ⚡ Automation")
    st.write("Automated notifications and complaint follow-ups.")

st.divider()

st.caption("CivicFix AI | AI-Powered Public Grievance Management System")   