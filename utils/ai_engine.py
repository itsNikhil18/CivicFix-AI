def analyse_complaint(title, category, description, location):

    text = f"{title} {category} {description}".lower()

    # 1. Complaint Classification
    categories = {
        "Road Damage": {
            "keywords": ["pothole", "road", "street damage", "broken road"],
            "department": "Public Works Department"
        },
        "Garbage": {
            "keywords": ["garbage", "waste", "trash", "dustbin", "rubbish"],
            "department": "Sanitation Department"
        },
        "Water Supply": {
            "keywords": ["water leakage", "water leak", "pipeline", "water supply"],
            "department": "Water Supply Department"
        },
        "Streetlight": {
            "keywords": ["streetlight", "street light", "electric pole", "lighting"],
            "department": "Electrical Department"
        },
        "Drainage": {
            "keywords": ["drainage", "sewage", "drain", "flooding"],
            "department": "Drainage Department"
        }
    }

    detected_issue = "General Civic Issue"
    department = "Municipal Corporation"

    for issue, details in categories.items():
        if any(word in text for word in details["keywords"]):
            detected_issue = issue
            department = details["department"]
            break

    # 2. Priority Detection
    critical_words = [
        "life threatening", "electrocution",
        "collapsed building", "danger to life",
        "serious injury", "major flooding"
    ]

    high_words = [
        "accident", "dangerous", "severe",
        "overflow", "heavy leakage",
        "blocked road", "injury",
        "traffic congestion", "vehicle damage"
    ]

    low_words = [
        "minor", "small issue",
        "slightly damaged"
    ]

    if any(word in text for word in critical_words):
        priority = "Critical"
        risk_level = "Critical"

    elif any(word in text for word in high_words):
        priority = "High"
        risk_level = "High"

    elif any(word in text for word in low_words):
        priority = "Low"
        risk_level = "Low"

    else:
        priority = "Medium"
        risk_level = "Medium"

    # 3. Sentiment Detection
    negative_words = [
        "angry", "frustrated", "unacceptable",
        "terrible", "worst", "disappointed"
    ]

    sentiment = (
        "Negative"
        if any(word in text for word in negative_words)
        else "Neutral"
    )

    # 4. Recommended Action
    recommended_action = (
        f"The {department} should inspect the issue "
        f"reported at {location} and take corrective action."
    )

    if priority == "High":
        recommended_action = (
            f"Arrange an urgent inspection at {location}. "
            f"The {department} should prioritize corrective action."
        )

    elif priority == "Critical":
        recommended_action = (
            f"Immediate safety measures and emergency inspection "
            f"are recommended at {location}. Notify the {department}."
        )

    # 5. Complaint Summary
    ai_summary = (
        f"A {priority.lower()} priority {detected_issue.lower()} "
        f"complaint has been reported at {location}."
    )

    # 6. Return Structured Analysis
    return {
        "detected_issue": detected_issue,
        "priority": priority,
        "department": department,
        "risk_level": risk_level,
        "sentiment": sentiment,
        "recommended_action": recommended_action,
        "ai_summary": ai_summary
    }