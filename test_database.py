from utils.database import get_supabase_client

try:

    supabase = get_supabase_client()

    print("================================")
    print("CIVICFIX AI DATABASE CONNECTION")
    print("================================")

    print("Supabase client initialized successfully!")

except Exception as e:

    print("Connection setup failed:", e)