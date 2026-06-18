import logging
from app.database import get_supabase_admin
from app.schemas.notification_schema import PushSubscription
from app.utils.push_notify import send_push_notification

logger = logging.getLogger(__name__)

async def save_push_subscription(user_id: str, subscription: PushSubscription) -> dict:
    db = get_supabase_admin()
    sub_data = {"endpoint": subscription.endpoint, "keys": {"p256dh": subscription.keys.p256dh, "auth": subscription.keys.auth}}
    result = db.table("users").update({"push_subscription": sub_data}).eq("user_id", user_id).execute()
    if not result.data:
        raise ValueError("Gagal simpan subscription / Failed to save subscription")
    return {"user_id": user_id, "subscribed": True}

async def send_house_notification(house_id: str, organiser_id: str) -> dict:
    db = get_supabase_admin()
    house_result = db.table("houses").select("*, users(name, push_subscription), groups(name, organiser_id)").eq("house_id", house_id).single().execute()
    if not house_result.data:
        raise ValueError("Rumah tidak dijumpai / House not found")
    house = house_result.data
    if house.get("groups", {}).get("organiser_id") != organiser_id:
        raise PermissionError("Anda bukan penganjur kumpulan ini / You are not the organiser")
    push_sub = house.get("users", {}).get("push_subscription")
    if not push_sub:
        _record_notification(house_id, house.get("group_id"), "no_subscription", "failed")
        return {"sent": 0, "failed": 0, "message": "Tuan rumah tiada push subscription"}
    group_name = house.get("groups", {}).get("name", "Kumpulan")
    success = send_push_notification(subscription=push_sub, title=f"Kumpulan {group_name} dalam perjalanan!", body="Kumpulan tahlil sedang menuju ke rumah anda. Bersedia ya!", data={"house_id": house_id, "group_id": house.get("group_id")})
    status = "sent" if success else "failed"
    _record_notification(house_id, house.get("group_id"), "webpush", status)
    return {"sent": 1 if success else 0, "failed": 0 if success else 1}

def _record_notification(house_id: str, group_id: str, method: str, status: str):
    try:
        db = get_supabase_admin()
        db.table("notifications").insert({"house_id": house_id, "group_id": group_id, "method": method, "status": status}).execute()
    except Exception as e:
        logger.error(f"Gagal rekod notifikasi: {e}")