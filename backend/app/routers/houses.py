from fastapi import APIRouter, HTTPException, status, Depends, Query
from app.schemas.house_schema import HouseCreate, HouseStatusUpdate
from app.services import house_service
from app.dependencies.auth import get_current_user, require_role

router = APIRouter(prefix="/houses", tags=["Houses"])

@router.post("", status_code=status.HTTP_201_CREATED)
async def register_house(payload: HouseCreate, current_user: dict = Depends(require_role("host"))):
    try:
        house = await house_service.register_house(payload, current_user["user_id"])
        return {"success": True, "message": "Rumah berjaya didaftarkan / House registered", "data": house}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.get("/nearest")
async def get_nearest(group_id: str = Query(...), lat: float = Query(...), lng: float = Query(...), limit: int = Query(default=5, ge=1, le=20), current_user: dict = Depends(require_role("organiser"))):
    try:
        houses = await house_service.get_nearest_houses(group_id, lat, lng, limit)
        return {"success": True, "message": "Rumah terdekat / Nearest houses", "data": houses}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.patch("/{house_id}/status")
async def update_status(house_id: str, payload: HouseStatusUpdate, current_user: dict = Depends(require_role("organiser"))):
    try:
        house = await house_service.update_house_status(house_id, payload, current_user["user_id"])
        return {"success": True, "message": "Status rumah dikemaskini / House status updated", "data": house}
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))