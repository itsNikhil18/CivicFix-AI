from utils.ai_engine import analyse_complaint

result = analyse_complaint(

    title="Large pothole on main road",

    category="Road Damage / Potholes",

    description=(
        "A large pothole is causing traffic congestion "
        "and damaging vehicles."
    ),

    location="Wanowrie, Pune"

)

print("\n========== CIVICFIX AI ANALYSIS ==========\n")

for key, value in result.items():

    print(f"{key.replace('_', ' ').title()}: {value}")

print("\n==========================================")