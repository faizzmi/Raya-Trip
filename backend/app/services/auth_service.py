import logging
from app.database import get_supabase, get_supabase_admin
from app.schemas.auth_schema import UserRegister, UserLogin

logger = logging.getLogger(__name__)

async def register_user(payload: UserRegister) -> dict:
    db = get_supabase_admin()
    fake_email = f"{payload.phone}@sptr.app"
    auth_response = db.auth.admin.create_user({"email": fake_email, "password": payload.password, "email_confirm": True})
    if not auth_response.user:
        raise ValueError("Gagal cipta akaun / Failed to create account")
    user_id = auth_response.user.id
    result = db.table("users").insert({"user_id": user_id, "name": payload.name, "phone": payload.phone, "role": payload.role}).execute()
    if not result.data:
        db.auth.admin.delete_user(user_id)
        raise ValueError("Gagal simpan profil / Failed to save profile")
    return result.data[0]

async def login_user(payload: UserLogin) -> dict:
    db = get_supabase()
    fake_email = f"{payload.phone}@sptr.app"
    auth_response = db.auth.sign_in_with_password({"email": fake_email, "password": payload.password})
    if not auth_response.user or not auth_response.session:
        raise ValueError("Nombor telefon atau kata laluan salah / Wrong phone or password")
    admin_db = get_supabase_admin()
    profile = admin_db.table("users").select("*").eq("user_id", auth_response.user.id).single().execute()
    return {"access_token": auth_response.session.access_token, "token_type": "bearer", "user": profile.data}

async def get_user_profile(user_id: str) -> dict:
    db = get_supabase_admin()
    result = db.table("users").select("*").eq("user_id", user_id).single().execute()
    if not result.data:
        raise ValueError("Pengguna tidak dijumpai / User not found")
    return result.data