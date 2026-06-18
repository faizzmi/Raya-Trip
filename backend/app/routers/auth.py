from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.auth_schema import UserRegister, UserLogin
from app.services import auth_service
from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(payload: UserRegister):
    try:
        user = await auth_service.register_user(payload)
        return {"success": True, "message": "Berjaya didaftar / Registered successfully", "data": {"user_id": user["user_id"], "name": user["name"], "role": user["role"]}}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Ralat pelayan / Server error")

@router.post("/login")
async def login(payload: UserLogin):
    try:
        result = await auth_service.login_user(payload)
        return {"success": True, "message": "Berjaya log masuk / Login successful", "data": result}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Ralat pelayan / Server error")

@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    return {"success": True, "message": "Profil pengguna / User profile", "data": current_user}