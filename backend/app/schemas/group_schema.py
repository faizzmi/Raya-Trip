from pydantic import BaseModel
from typing import Literal
from datetime import date

class GroupCreate(BaseModel):
    name: str
    event_date: date

class LocationUpdate(BaseModel):
    lat: float
    lng: float
    method: Literal["gps", "manual"] = "gps"

class GroupResponse(BaseModel):
    group_id: str
    name: str
    organiser_id: str
    event_date: str
    status: str
    current_lat: float | None = None
    current_lng: float | None = None
    updated_at: str | None = None

class RouteHouse(BaseModel):
    house_id: str
    host_user_id: str
    address: str
    lat: float
    lng: float
    status: str
    visit_order: int | None = None
    distance_km: float | None = None
    eta_minutes: int | None = None