from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.notification_schema import PushSubscription
from app.services import notification_service
from app.dependencies.auth import get_current_user, require_role

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/subscribe")
async def subscribe(payload: PushSubscription, current_user: dict = Depends(get_current_user)):
    try:
        result = await notification_service.save_push_subscription(current_user["user_id"], payload)
        return {"success": True, "message": "Langganan berjaya disimpan / Subscription saved", "data": result}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.post("/{house_id}")
async def send_notification(house_id: str, current_user: dict = Depends(require_role("organiser"))):
    try:
        result = await notification_service.send_house_notification(house_id, current_user["user_id"])
        return {"success": True, "message": "Notifikasi dihantar / Notification sent", "data": result}
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))