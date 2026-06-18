from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.group_schema import GroupCreate, LocationUpdate
from app.services import group_service
from app.dependencies.auth import get_current_user, require_role

router = APIRouter(prefix="/groups", tags=["Groups"])

@router.post("", status_code=status.HTTP_201_CREATED)
async def create_group(payload: GroupCreate, current_user: dict = Depends(require_role("organiser"))):
    try:
        group = await group_service.create_group(payload, current_user["user_id"])
        return {"success": True, "message": "Kumpulan berjaya dicipta / Group created", "data": group}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/{group_id}")
async def get_group(group_id: str, current_user: dict = Depends(get_current_user)):
    try:
        group = await group_service.get_group(group_id)
        return {"success": True, "message": "Butiran kumpulan / Group details", "data": group}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.patch("/{group_id}/location")
async def update_location(group_id: str, payload: LocationUpdate, current_user: dict = Depends(require_role("organiser"))):
    try:
        group = await group_service.update_group_location(group_id, payload, current_user["user_id"])
        return {"success": True, "message": "Lokasi dikemaskini / Location updated", "data": group}
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/{group_id}/route")
async def get_route(group_id: str, current_user: dict = Depends(get_current_user)):
    try:
        route = await group_service.get_group_route(group_id)
        return {"success": True, "message": "Laluan kumpulan / Group route", "data": route}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))