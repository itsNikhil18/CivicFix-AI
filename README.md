# 🏙️ CivicFix AI
### AI-Powered Public Grievance Management System

**Smarter Cities. Faster Solutions.**

CivicFix AI is a digital public grievance management platform designed to simplify the process of reporting, analysing and tracking civic infrastructure problems.

The system allows citizens to submit complaints about public issues such as road damage, garbage overflow, water leakage and broken streetlights. It analyses complaints using a rule-based intelligence engine, identifies their priority and responsible department, and automates notifications and escalation workflows.

---
🚀 **Live Demo:** [CivicFix AI](https://civicfix-ai-pnvnnzgbt3rhutezkptkjd.streamlit.app/)

## 🚀 Key Features

### 1. Citizen Complaint Submission
- Submit complaints through an interactive form.
- Select complaint categories.
- Enter city and exact location.
- Upload supporting complaint images.
- Receive a unique Complaint ID.

### 2. Intelligent Complaint Analysis
- Automatic issue classification.
- Priority detection: Low, Medium, High and Critical.
- Responsible department identification.
- Public safety risk assessment.
- Citizen sentiment detection.
- Automated complaint summaries.
- Recommended corrective actions.

**Note:** The current analysis engine uses rule-based logic and keyword detection. It does not currently use a live generative AI model.

### 3. Admin Dashboard
- View all submitted complaints.
- Monitor complaint statistics.
- Analyse priority distribution.
- View department-wise complaints.
- Search and filter complaint records.
- Update complaint status.
- Assign complaints to departments.
- Identify overdue complaints.

### 4. Complaint Tracking
- Track complaints using Complaint ID and registered email.
- View complaint details.
- Check current status and priority.
- View assigned department.
- Access complaint analysis.

### 5. Workflow Automation
- Automated complaint notification emails.
- Scheduled complaint escalation.
- High and Critical priority escalation.
- Overdue complaint monitoring.
- Prevention of duplicate escalation notifications using database timestamps.

### 6. Image Management
- Upload complaint images.
- Store images using Supabase Storage.
- Retrieve images for authorised dashboard viewing.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| Streamlit | User interface |
| Supabase | Database and storage |
| n8n | Workflow automation |
| Pandas | Data processing and analytics |
| Requests | HTTP communication |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```text
             CITIZEN
                |
                v
       STREAMLIT APPLICATION
                |
                v
       COMPLAINT SUBMISSION
                |
                v
      RULE-BASED INTELLIGENCE
                |
       ---------------------
       |         |         |
    Priority  Department  Risk
       |         |         |
       ---------------------
                |
                v
          SUPABASE DB
                |
        ----------------
        |              |
        v              v
   ADMIN DASHBOARD   N8N AUTOMATION
        |              |
        v              v
   Manage Status    Gmail Alerts
   Assign Department    |
                        v
                 Scheduled Escalation
```

---

## 📂 Project Structure

```text
CivicFix-AI/
│
├── assets/
│
├── pages/
│   ├── dashboard.py
│   ├── my_complaints.py
│   └── submit_complaint.py
│
├── utils/
│   ├── ai_engine.py
│   └── database.py
│
├── app.py
├── requirements.txt
├── .gitignore
├── test_ai.py
└── test_database.py
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Supabase account
- n8n installation
- Gmail account for email automation

### Step 1: Clone the Repository

```bash
git clone https://github.com/itsNikhil18/CivicFix-AI.git
```

### Step 2: Navigate to the Project

```bash
cd CivicFix-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own credentials:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_publishable_key
SUPABASE_SERVICE_ROLE_KEY=your_supabase_secret_key
ADMIN_PASSWORD=your_admin_password
N8N_WEBHOOK_URL=your_n8n_production_webhook_url
```

Never upload your `.env` file or expose your database credentials.

### Step 6: Configure Supabase

1. Create a Supabase project.
2. Create the `complaints` table with the required project columns.
3. Configure the required Row Level Security policies.
4. Create a private Storage bucket named `complaint-images`.
5. Configure the application credentials in your `.env` file.

### Step 7: Configure n8n

1. Start your n8n instance.
2. Configure the complaint notification workflow.
3. Connect the Gmail account.
4. Configure the scheduled escalation workflow.
5. Add the production webhook URL to `.env`.

### Step 8: Run the Application

```bash
streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

---

## 🔄 Application Workflow

1. A citizen submits a civic complaint.
2. The intelligence engine analyses the complaint.
3. The system identifies the issue, priority and responsible department.
4. Complaint information is stored in Supabase.
5. Supporting images are uploaded to Supabase Storage.
6. n8n triggers automated email notifications.
7. Administrators manage complaints through the dashboard.
8. Scheduled automation checks for urgent and overdue complaints.
9. Citizens track complaint progress using their Complaint ID and registered email.

---

## 🔐 Security Considerations

- Environment variables are used to manage application credentials.
- Sensitive configuration files are excluded using `.gitignore`.
- Supabase Storage uses a private bucket for complaint images.
- Admin access is protected using a password gate.
- Citizen complaint tracking checks the registered email address.

**Important:** The current authentication implementation is suitable for a project demonstration, not production-grade public deployment. Stronger authentication, access controls, rate limiting and database security policies should be implemented before real-world deployment.

---

## 🔮 Future Enhancements

- Integration with a real generative AI model.
- Multilingual complaint submission.
- Interactive geographical complaint maps.
- Advanced analytics and reporting.
- Real-time complaint status notifications.
- Stronger citizen and administrator authentication.
- Cloud deployment and always-on workflow automation.

---

## 👨‍💻 Developer

**Designed & Developed by Nicksss**

MCA Student | AI Automation & Generative AI Enthusiast

GitHub: https://github.com/itsNikhil18

---

## 📄 License

This project is available for educational and portfolio purposes.