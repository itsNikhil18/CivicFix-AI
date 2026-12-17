import streamlit as st
import uuid
import json
import os
import requests
import re

from dotenv import load_dotenv
from utils.database import insert_complaint, upload_complaint_image
from utils.ai_engine import analyse_complaint

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Submit Complaint | CivicFix AI",
    page_icon="📝",
    layout="wide"
)

load_dotenv()
def get_config(key):
    try:
        value = st.secrets.get(key)
        if value:
            return str(value)
    except Exception:
        pass

    return os.getenv(key)


N8N_WEBHOOK_URL = get_config("N8N_WEBHOOK_URL")


# --------------------------------------------------
# CALCITE DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #F7F5F2;
    color: #3C4044;
}

.main .block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1300px;
}

/* HEADINGS */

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
    color: white !important;
}

/* PAGE HERO */

.page-hero {
    background: linear-gradient(120deg, #3C4044, #55595D);
    border-left: 7px solid #FD7B41;
    border-radius: 16px;
    padding: 35px;
    margin-bottom: 25px;
    box-shadow: 0 6px 20px rgba(60,64,68,0.10);
}

.page-hero h1 {
    color: white !important;
    font-size: 36px;
    margin-bottom: 10px;
}

.page-hero p {
    color: #EDBF9B !important;
    font-size: 16px;
}

/* FORM CONTAINER */

div[data-testid="stForm"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DED8;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 5px 20px rgba(60,64,68,0.05);
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #3C4044 !important;
    border: 1px solid #D5D0CC !important;
    border-radius: 8px !important;
    min-height: 43px;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #888888 !important;
    opacity: 1 !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label {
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

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background-color: #F7F5F2;
    border: 1px dashed #FD7B41;
    border-radius: 10px;
    padding: 12px;
}

[data-testid="stFileUploader"] * {
    color: #3C4044;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background-color: #FD7B41 !important;
    color: white !important;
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
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(253,123,65,0.20);
}

/* SECTION LABEL */

.section-label {
    color: #FD7B41;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 5px;
}

/* SUCCESS / ANALYSIS */

.analysis-card {
    background: white;
    border: 1px solid #E5DED8;
    border-left: 5px solid #FD7B41;
    border-radius: 12px;
    padding: 22px;
    margin-top: 15px;
}

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E5DED8;
    border-radius: 10px;
    padding: 15px;
}

[data-testid="stMetricValue"] {
    color: #FD7B41 !important;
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

/* MOBILE */

@media(max-width: 768px) {
    .main .block-container {
        padding: 1rem;
    }

    .page-hero {
        padding: 25px;
    }

    .page-hero h1 {
        font-size: 27px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# INDIAN CITY DATABASE
# --------------------------------------------------

INDIAN_CITIES = {
    "Andhra Pradesh": [
        "Amaravati", "Anantapur", "Chittoor", "Eluru",
        "Guntur", "Kadapa", "Kakinada", "Kurnool",
        "Machilipatnam", "Nellore", "Ongole",
        "Rajahmundry", "Tirupati", "Vijayawada", "Visakhapatnam"
    ],

    "Arunachal Pradesh": [
        "Itanagar", "Naharlagun", "Pasighat", "Tawang", "Ziro"
    ],

    "Assam": [
        "Dibrugarh", "Dispur", "Guwahati", "Jorhat",
        "Nagaon", "Silchar", "Tezpur", "Tinsukia"
    ],

    "Bihar": [
        "Arrah", "Begusarai", "Bhagalpur", "Bihar Sharif",
        "Darbhanga", "Gaya", "Muzaffarpur", "Patna",
        "Purnia", "Samastipur", "Sasaram"
    ],

    "Chhattisgarh": [
        "Ambikapur", "Bhilai", "Bilaspur", "Dhamtari",
        "Durg", "Jagdalpur", "Korba", "Raipur", "Rajnandgaon"
    ],

    "Goa": [
        "Mapusa", "Margao", "Panaji", "Ponda", "Vasco da Gama"
    ],

    "Gujarat": [
        "Ahmedabad", "Anand", "Bharuch", "Bhavnagar",
        "Bhuj", "Gandhinagar", "Jamnagar", "Junagadh",
        "Mehsana", "Morbi", "Nadiad", "Rajkot",
        "Surat", "Vadodara", "Valsad", "Vapi"
    ],

    "Haryana": [
        "Ambala", "Faridabad", "Gurugram", "Hisar",
        "Karnal", "Panipat", "Rohtak", "Sonipat", "Yamunanagar"
    ],

    "Himachal Pradesh": [
        "Baddi", "Dharamshala", "Hamirpur", "Kullu",
        "Mandi", "Shimla", "Solan", "Una"
    ],

    "Jharkhand": [
        "Bokaro", "Deoghar", "Dhanbad", "Giridih",
        "Hazaribagh", "Jamshedpur", "Ranchi"
    ],

    "Karnataka": [
        "Bagalkot", "Ballari", "Belagavi", "Bengaluru",
        "Bidar", "Chikkamagaluru", "Davanagere", "Dharwad",
        "Gadag", "Hassan", "Hubballi", "Kalaburagi",
        "Karwar", "Kolar", "Mandya", "Mangaluru",
        "Mysuru", "Raichur", "Shivamogga", "Tumakuru",
        "Udupi", "Vijayapura"
    ],

    "Kerala": [
        "Alappuzha", "Kannur", "Kochi", "Kollam",
        "Kottayam", "Kozhikode", "Malappuram",
        "Palakkad", "Thiruvananthapuram", "Thrissur"
    ],

    "Madhya Pradesh": [
        "Bhopal", "Burhanpur", "Dewas", "Gwalior",
        "Indore", "Jabalpur", "Khandwa", "Ratlam",
        "Rewa", "Sagar", "Satna", "Ujjain"
    ],

    "Maharashtra": [
        "Ahilyanagar", "Akola", "Amravati", "Aurangabad",
        "Baramati", "Chhatrapati Sambhajinagar", "Dhule",
        "Jalgaon", "Kolhapur", "Latur", "Mumbai",
        "Nagpur", "Nanded", "Nashik", "Panvel",
        "Pune", "Ratnagiri", "Sangli", "Satara",
        "Solapur", "Thane", "Vasai-Virar"
    ],

    "Manipur": [
        "Bishnupur", "Churachandpur", "Imphal", "Thoubal"
    ],

    "Meghalaya": [
        "Jowai", "Nongpoh", "Shillong", "Tura"
    ],

    "Mizoram": [
        "Aizawl", "Champhai", "Kolasib", "Lunglei"
    ],

    "Nagaland": [
        "Dimapur", "Kohima", "Mokokchung", "Tuensang"
    ],

    "Odisha": [
        "Balasore", "Berhampur", "Bhubaneswar", "Cuttack",
        "Puri", "Rourkela", "Sambalpur"
    ],

    "Punjab": [
        "Amritsar", "Bathinda", "Jalandhar", "Ludhiana",
        "Mohali", "Pathankot", "Patiala"
    ],

    "Rajasthan": [
        "Ajmer", "Alwar", "Bharatpur", "Bikaner",
        "Jaipur", "Jodhpur", "Kota", "Sikar", "Udaipur"
    ],

    "Sikkim": [
        "Gangtok", "Gyalshing", "Mangan", "Namchi"
    ],

    "Tamil Nadu": [
        "Chennai", "Coimbatore", "Dindigul", "Erode",
        "Hosur", "Kanchipuram", "Karur", "Madurai",
        "Salem", "Thanjavur", "Tiruchirappalli",
        "Tirunelveli", "Tiruppur", "Vellore"
    ],

    "Telangana": [
        "Hyderabad", "Karimnagar", "Khammam",
        "Mahbubnagar", "Nizamabad", "Warangal"
    ],

    "Tripura": [
        "Agartala", "Dharmanagar", "Udaipur"
    ],

    "Uttar Pradesh": [
        "Agra", "Aligarh", "Ayodhya", "Bareilly",
        "Etawah", "Firozabad", "Ghaziabad", "Gorakhpur",
        "Jhansi", "Kanpur", "Lucknow", "Mathura",
        "Meerut", "Moradabad", "Noida", "Prayagraj",
        "Saharanpur", "Varanasi"
    ],

    "Uttarakhand": [
        "Dehradun", "Haridwar", "Haldwani",
        "Kashipur", "Roorkee", "Rudrapur"
    ],

    "West Bengal": [
        "Asansol", "Bardhaman", "Durgapur",
        "Howrah", "Kolkata", "Kharagpur",
        "Siliguri"
    ],

    "Andaman and Nicobar Islands": [
        "Port Blair"
    ],

    "Chandigarh": [
        "Chandigarh"
    ],

    "Dadra and Nagar Haveli and Daman and Diu": [
        "Daman", "Silvassa"
    ],

    "Delhi": [
        "Delhi", "New Delhi"
    ],

    "Jammu and Kashmir": [
        "Anantnag", "Baramulla", "Jammu", "Srinagar"
    ],

    "Ladakh": [
        "Kargil", "Leh"
    ],

    "Lakshadweep": [
        "Kavaratti"
    ],

    "Puducherry": [
        "Karaikal", "Mahe", "Puducherry", "Yanam"
    ]
}

CITY_OPTIONS = sorted([
    f"{city}, {state}"
    for state, cities in INDIAN_CITIES.items()
    for city in cities
])


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.markdown(
"""
<style>
/* SIDEBAR */

[data-testid="stSidebar"] {
    background-color: #3C4044;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* SIDEBAR NAVIGATION HOVER */

[data-testid="stSidebar"] a {
    border-radius: 8px !important;
    transition: all 0.25s ease !important;
}

[data-testid="stSidebar"] a:hover {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
}

/* ACTIVE PAGE */

[data-testid="stSidebar"] a[aria-current="page"] {
    background-color: #FD7B41 !important;
    color: #FFFFFF !important;
}
</style>
""",
unsafe_allow_html=True
)

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.markdown(
"""
<div class="page-hero">
    <div style="color:#EDBF9B; font-size:13px; font-weight:800; letter-spacing:2px;">
        CIVIC ISSUE REPORTING
    </div>
    <h1>📝 Submit a Complaint</h1>
    <p>
        Help improve your city by reporting public infrastructure problems.
        Our intelligence engine will analyse your complaint and identify its priority.
    </p>
</div>
""",
unsafe_allow_html=True
)


# --------------------------------------------------
# COMPLAINT FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-label">STEP 01 — COMPLAINT DETAILS</div>',
    unsafe_allow_html=True
)

st.markdown("## Tell us about the problem")

with st.form("complaint_form"):

    title = st.text_input(
        "Complaint Title *",
        placeholder="Example: Large pothole near main road"
    )

    category = st.selectbox(
        "Complaint Category *",
        [
            "Road Damage / Potholes",
            "Garbage Overflow",
            "Water Leakage",
            "Broken Streetlights",
            "Drainage Problems",
            "Public Infrastructure Damage",
            "Other"
        ]
    )

    st.markdown("### 📍 Location Information")

    city_selection = st.selectbox(
        "Search and select your city *",
        options=["Select a city"] + CITY_OPTIONS + ["Other / Not listed"],
        help="Type a city name to search. Cities are displayed with their state."
    )

    manual_city = ""

    if city_selection == "Other / Not listed":
        manual_city = st.text_input(
            "Enter your city and state *",
            placeholder="Example: A small town, Maharashtra"
        )

    col1, col2 = st.columns(2)

    with col1:
        location = st.text_input(
            "Exact Location *",
            placeholder="Example: Near railway station, Main Road"
        )

    with col2:
        citizen_email = st.text_input(
            "Your Email Address *",
            placeholder="example@email.com"
        )

    st.markdown("### 📝 Describe the Issue")

    description = st.text_area(
        "Complaint Description *",
        placeholder=(
            "Describe the problem, its location, "
            "severity and how it affects the public..."
        ),
        height=150
    )

    st.markdown("### 📷 Supporting Evidence")

    uploaded_image = st.file_uploader(
        "Upload a photograph of the issue (Optional)",
        type=["jpg", "jpeg", "png"],
        help="Accepted formats: JPG, JPEG and PNG."
    )

    if uploaded_image:
        st.image(
            uploaded_image,
            caption="Selected complaint image",
            width=300
        )

    st.caption("* Required fields")

    submitted = st.form_submit_button(
        "🚀 Submit Complaint",
        use_container_width=True
    )


# --------------------------------------------------
# PROCESS SUBMISSION
# --------------------------------------------------

if submitted:

    if not title.strip():
        st.error("Please enter a complaint title.")

    elif city_selection == "Select a city":
        st.error("Please select your city.")

    elif city_selection == "Other / Not listed" and not manual_city.strip():
        st.error("Please enter your city and state.")

    elif not location.strip():
        st.error("Please enter the exact location.")

    elif not citizen_email.strip():
        st.error("Please enter your email address.")

    elif not re.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+",
        citizen_email.strip()
    ):
        st.error("Please enter a valid email address.")

    elif not description.strip():
        st.error("Please describe the problem.")

    else:

        city = (
            manual_city.strip()
            if city_selection == "Other / Not listed"
            else city_selection.split(",")[0]
        )

        complaint_id = (
            "CFA-" + str(uuid.uuid4())[:8].upper()
        )

        try:

            # STEP 1: INTELLIGENCE ANALYSIS

            with st.spinner("Analysing your complaint..."):

                analysis = analyse_complaint(
                    title=title.strip(),
                    category=category,
                    description=description.strip(),
                    location=location.strip()
                )

            # STEP 2: IMAGE UPLOAD

            image_path = None

            if uploaded_image is not None:

                with st.spinner("Uploading complaint image..."):

                    image_path = upload_complaint_image(
                        uploaded_image,
                        complaint_id
                    )

            # STEP 3: DATABASE RECORD

            complaint_data = {
                "complaint_id": complaint_id,
                "title": title.strip(),
                "category": category,
                "city": city,
                "location": location.strip(),
                "image_url": image_path,
                "citizen_email": citizen_email.strip().lower(),
                "description": description.strip(),
                "status": "Pending",
                "priority": analysis["priority"],
                "department": analysis["department"],
                "ai_analysis": json.dumps(analysis)
            }

            # STEP 4: SAVE TO SUPABASE

            with st.spinner("Saving your complaint..."):

                insert_complaint(complaint_data)

            # STEP 5: N8N AUTOMATION

            if N8N_WEBHOOK_URL:

                try:

                    response = requests.post(
                        N8N_WEBHOOK_URL,
                        json={
                            "complaint": complaint_data,
                            "ai_analysis": analysis
                        },
                        timeout=10
                    )

                    response.raise_for_status()

                    st.success(
                        "Email notification workflow triggered successfully!"
                    )

                except requests.RequestException:

                    st.warning(
                        "Your complaint was saved, but the email notification "
                        "could not be triggered. Please contact the administrator."
                    )

            else:

                st.warning(
                    "Your complaint was saved, but the notification "
                    "service is not configured."
                )

            # STEP 6: SUCCESS MESSAGE

            st.balloons()

            st.success("Your complaint has been submitted successfully!")

            st.markdown("""
            <div class="analysis-card">
                <h3>🎫 Your Complaint Reference</h3>
                <p style="color:#777;">
                    Keep this reference number safe to track your complaint.
                </p>
            </div>
            """, unsafe_allow_html=True)

            st.code(complaint_id)

            st.info(
                "To track your complaint, visit Track Complaint "
                "and enter this Complaint ID along with your registered email."
            )

            # STEP 7: ANALYSIS RESULTS

            st.divider()

            st.markdown("## 🤖 Complaint Analysis")

            st.caption(
                "The CivicFix AI rule-based intelligence engine has analysed your report."
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Priority",
                analysis["priority"]
            )

            col2.metric(
                "Department",
                analysis["department"]
            )

            col3.metric(
                "Risk Level",
                analysis["risk_level"]
            )

            st.markdown("""
            <div class="analysis-card">
                <h3>Analysis Results</h3>
            </div>
            """, unsafe_allow_html=True)

            st.write(
                "**Detected Issue:**",
                analysis["detected_issue"]
            )

            st.write(
                "**Citizen Sentiment:**",
                analysis["sentiment"]
            )

            st.write(
                "**Recommended Action:**",
                analysis["recommended_action"]
            )

            st.write(
                "**Complaint Summary:**",
                analysis["ai_summary"]
            )

            if image_path:
                st.success("Complaint photograph uploaded successfully.")

            st.caption(
                "Analysis provided by CivicFix AI Rule-Based Intelligence Engine."
            )

        except Exception:
            st.error(
                "Something went wrong while processing your complaint. "
                "Please check your connection or contact the administrator."
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
"""
<div class="custom-footer">
    <strong>🏙️ CivicFix AI</strong><br>
    AI-Powered Public Grievance Management System<br>
    Designed and Developed by <strong>Nicksss</strong><br>
    © 2026 Nicksss. All Rights Reserved.
</div>
""",
unsafe_allow_html=True
)