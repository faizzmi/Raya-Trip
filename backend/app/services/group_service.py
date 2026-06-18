import logging
from datetime import datetime
from app.database import get_supabase_admin
from app.schemas.group_schema import GroupCreate, LocationUpdate
from app.utils.haversine import haversine, sort_by_distance, estimate_arrival_minutes

logger = logging.getLogger(__name__)

async def create_group(payload: GroupCreate, organiser_id: str) -> dict:
    db = get_supabase_admin()
    result = db.table("groups").insert({"name": payload.name, "organiser_id": organiser_id, "event_date": payload.event_date.isoformat(), "status": "active"}).execute()
    if not result.data:
        raise ValueError("Gagal cipta kumpulan / Failed to create group")
    db.table("users").update({"group_id": result.data[0]["group_id"]}).eq("user_id", organiser_id).execute()
    return result.data[0]

async def get_group(group_id: str) -> dict:
    db = get_supabase_admin()
    result = db.table("groups").select("*").eq("group_id", group_id).single().execute()
    if not result.data:
        raise ValueError("Kumpulan tidak dijumpai / Group not found")
    return result.data

async def update_group_location(group_id: str, payload: LocationUpdate, organiser_id: str) -> dict:
    db = get_supabase_admin()
    group = await get_group(group_id)
    if group["organiser_id"] != organiser_id:
        raise PermissionError("Anda bukan penganjur kumpulan ini / You are not the organiser")
    result = db.table("groups").update({"current_lat": payload.lat, "current_lng": payload.lng, "updated_at": datetime.utcnow().isoformat()}).eq("group_id", group_id).execute()
    if not result.data:
        raise ValueError("Gagal kemaskini lokasi / Failed to update location")
    return result.data[0]

async def get_group_route(group_id: str) -> list[dict]:
    db = get_supabase_admin()
    group = await get_group(group_id)
    houses_result = db.table("houses").select("*").eq("group_id", group_id).execute()
    houses = houses_result.data or []
    if group.get("current_lat") and group.get("current_lng"):
        curr_lat = float(group["current_lat"])
        curr_lng = float(group["current_lng"])
        for house in houses:
            dist = haversine(curr_lat, curr_lng, float(house["lat"]), float(house["lng"]))
            house["distance_km"] = round(dist, 2)
            house["eta_minutes"] = estimate_arrival_minutes(dist)
        waiting = [h for h in houses if h["status"] == "waiting"]
        others = [h for h in houses if h["status"] != "waiting"]
        houses = others + sort_by_distance(curr_lat, curr_lng, waiting)
    return houses