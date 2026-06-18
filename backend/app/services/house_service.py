import logging
from app.database import get_supabase_admin
from app.schemas.house_schema import HouseCreate, HouseStatusUpdate
from app.utils.haversine import haversine, sort_by_distance, estimate_arrival_minutes

logger = logging.getLogger(__name__)

async def register_house(payload: HouseCreate, host_user_id: str) -> dict:
    db = get_supabase_admin()
    group_result = db.table("groups").select("group_id, status").eq("group_id", payload.group_id).single().execute()
    if not group_result.data:
        raise ValueError("Kumpulan tidak dijumpai / Group not found")
    if group_result.data["status"] != "active":
        raise ValueError("Kumpulan sudah tamat / Group is no longer active")
    existing = db.table("houses").select("house_id").eq("host_user_id", host_user_id).eq("group_id", payload.group_id).execute()
    if existing.data:
        raise ValueError("Anda sudah mendaftar untuk kumpulan ini / Already registered")
    result = db.table("houses").insert({"host_user_id": host_user_id, "group_id": payload.group_id, "address": payload.address, "lat": payload.lat, "lng": payload.lng, "status": "waiting"}).execute()
    if not result.data:
        raise ValueError("Gagal daftar rumah / Failed to register house")
    db.table("users").update({"group_id": payload.group_id}).eq("user_id", host_user_id).execute()
    return result.data[0]

async def get_nearest_houses(group_id: str, current_lat: float, current_lng: float, limit: int = 5) -> list[dict]:
    db = get_supabase_admin()
    result = db.table("houses").select("*").eq("group_id", group_id).eq("status", "waiting").execute()
    houses = result.data or []
    if not houses:
        return []
    for house in houses:
        dist = haversine(current_lat, current_lng, float(house["lat"]), float(house["lng"]))
        house["distance_km"] = round(dist, 2)
        house["eta_minutes"] = estimate_arrival_minutes(dist)
    return sort_by_distance(current_lat, current_lng, houses)[:limit]

async def update_house_status(house_id: str, payload: HouseStatusUpdate, organiser_id: str) -> dict:
    db = get_supabase_admin()
    house_result = db.table("houses").select("*, groups(organiser_id)").eq("house_id", house_id).single().execute()
    if not house_result.data:
        raise ValueError("Rumah tidak dijumpai / House not found")
    if house_result.data.get("groups", {}).get("organiser_id") != organiser_id:
        raise PermissionError("Anda bukan penganjur kumpulan ini / You are not the organiser")
    result = db.table("houses").update({"status": payload.status}).eq("house_id", house_id).execute()
    if not result.data:
        raise ValueError("Gagal kemaskini status / Failed to update status")
    return result.data[0]