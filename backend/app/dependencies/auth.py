from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.database import get_supabase_admin

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    token = credentials.credentials
    db = get_supabase_admin()
    try:
        auth_response = db.auth.get_user(token)
        if not auth_response.user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token tidak sah / Invalid token")
        user_id = auth_response.user.id
        result = db.table("users").select("*").eq("user_id", user_id).single().execute()
        if not result.data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profil pengguna tidak dijumpai / User profile not found")
        return result.data
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Tidak dibenarkan / Unauthorized")

def require_role(*roles: str):
    async def role_checker(current_user: dict = Depends(get_current_user)) -> dict:
        if current_user.get("role") not in roles:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Akses ditolak / Access denied. Peranan diperlukan: {', '.join(roles)}")
        return current_user
    return role_checker