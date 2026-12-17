import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")


# Client for public complaint submission
def get_supabase_client():
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("Supabase credentials missing!")

    return create_client(SUPABASE_URL, SUPABASE_KEY)


# Secure client for admin operations
def get_admin_supabase_client():
    if not SUPABASE_URL or not SUPABASE_SERVICE_ROLE_KEY:
        raise ValueError("Supabase admin credentials missing!")

    return create_client(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY)


# Insert complaint
def insert_complaint(complaint_data):
    try:
        supabase = get_supabase_client()

        response = (
            supabase.table("complaints")
            .insert(complaint_data, returning="minimal")
            .execute()
        )

        return True

    except Exception as e:
        print("SUPABASE INSERT ERROR:", repr(e))
        raise e


# Retrieve all complaints for admin dashboard
def get_all_complaints():
    try:
        supabase = get_admin_supabase_client()

        response = (
            supabase.table("complaints")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        print("DASHBOARD FETCH RESULT:", response.data)

        return response.data

    except Exception as e:
        print("DASHBOARD FETCH ERROR:", repr(e))
        raise e


# Update complaint status
def update_complaint_status(complaint_id, new_status):
    supabase = get_admin_supabase_client()

    response = (
        supabase.table("complaints")
        .update({"status": new_status})
        .eq("complaint_id", complaint_id)
        .execute()
    )

    return response.data
def upload_complaint_image(file, complaint_id):
    try:
        supabase = get_admin_supabase_client()

        file_extension = file.name.rsplit(".", 1)[-1].lower()

        if file_extension not in ["jpg", "jpeg", "png"]:
            raise ValueError("Only JPG and PNG images are allowed.")

        file_path = f"{complaint_id}/{complaint_id}.{file_extension}"

        file_bytes = file.getvalue()

        if len(file_bytes) > 5 * 1024 * 1024:
            raise ValueError("Image size must not exceed 5 MB.")

        content_type = (
            "image/png" if file_extension == "png"
            else "image/jpeg"
        )

        supabase.storage.from_("complaint-images").upload(
            file_path,
            file_bytes,
            file_options={
                "content-type": content_type,
                "upsert": "false"
            }
        )

        return file_path

    except Exception as e:
        print("IMAGE UPLOAD ERROR:", repr(e))
        raise e


def get_complaint_image_url(file_path):
    supabase = get_admin_supabase_client()

    response = supabase.storage.from_("complaint-images").create_signed_url(
        file_path,
        3600
    )

    return response["signedURL"]