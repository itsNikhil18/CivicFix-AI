import streamlit as st
import uuid
import json
import os
import requests

from dotenv import load_dotenv
from utils.database import insert_complaint, upload_complaint_image
from utils.ai_engine import analyse_complaint

# Load environment variables
load_dotenv()

N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")

# Page configuration
st.set_page_config(
    page_title="Submit Complaint | CivicFix AI",
    page_icon="📝",
    layout="wide"
)

# Styling
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}
h1, h2, h3 {
    color: #102A43 !important;
}
</style>
""", unsafe_allow_html=True)


# Page Header
st.title("📝 Submit a Complaint")

st.write(
    "Report public infrastructure problems. "
    "CivicFix AI will analyse your complaint."
)

st.divider()


# Complaint Form
with st.form("complaint_form"):

    title = st.text_input(
        "Complaint Title",
        placeholder="Example: Large pothole near main road"
    )

    category = st.selectbox(
        "Select Complaint Category",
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

    col1, col2 = st.columns(2)

    with col1:
        city = st.text_input("City")

    with col2:
        location = st.text_input("Exact Location")

    citizen_email = st.text_input(
        "Your Email Address"
    )

    description = st.text_area(
        "Describe the Problem",
        height=150
    )

    uploaded_image = st.file_uploader(
        "Upload Complaint Image (Optional)",
        type=["jpg", "jpeg", "png"]
    )

    submitted = st.form_submit_button(
        "🚀 Submit Complaint",
        use_container_width=True
    )


# Process Submission
if submitted:

    if not all([
        title.strip(),
        city.strip(),
        location.strip(),
        description.strip(),
        citizen_email.strip()
    ]):
        st.error("Please fill in all required fields.")

    elif "@" not in citizen_email or "." not in citizen_email:
        st.error("Please enter a valid email address.")

    else:

        complaint_id = (
            "CFA-" + str(uuid.uuid4())[:8].upper()
        )

        try:

            # STEP 1: AI Analysis
            with st.spinner("Analysing your complaint..."):

                analysis = analyse_complaint(
                    title=title,
                    category=category,
                    description=description,
                    location=location
                )

            # STEP 2: Upload Image
            image_path = None

            if uploaded_image is not None:

                with st.spinner("Uploading complaint image..."):

                    image_path = upload_complaint_image(
                        uploaded_image,
                        complaint_id
                    )

            # STEP 3: Prepare Database Record
            complaint_data = {
                "complaint_id": complaint_id,
                "title": title.strip(),
                "category": category,
                "city": city.strip(),
                "location": location.strip(),
                "image_url": image_path,
                "citizen_email": citizen_email.strip().lower(),
                "description": description.strip(),
                "status": "Pending",
                "priority": analysis["priority"],
                "department": analysis["department"],
                "ai_analysis": json.dumps(analysis)
            }

            # STEP 4: Save to Supabase
            with st.spinner("Saving complaint..."):

                insert_complaint(complaint_data)

            # STEP 5: Trigger n8n Workflow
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

                except requests.RequestException as webhook_error:

                    st.warning(
                        f"Complaint saved, but email notification failed: "
                        f"{webhook_error}"
                    )

            else:

                st.warning(
                    "Complaint saved, but N8N_WEBHOOK_URL "
                    "is missing from your .env file."
                )

            # STEP 6: Display Success
            st.success("Complaint submitted successfully!")

            st.subheader("Your Complaint ID")

            st.code(complaint_id)

            st.info(
                "Save this Complaint ID. You will need it "
                "along with your registered email to track your complaint."
            )

            # STEP 7: Display AI Analysis
            st.divider()

            st.subheader("🤖 CivicFix AI Analysis")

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
                st.success("Complaint image uploaded successfully.")

            st.caption(
                "Powered by CivicFix AI Rule-Based Intelligence Engine."
            )

            st.balloons()

        except Exception as e:

            st.error(
                f"Error processing complaint: {e}"
            )


st.divider()

st.caption(
    "CivicFix AI | AI-Powered Public Grievance Management"
)