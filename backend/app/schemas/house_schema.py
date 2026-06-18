from pydantic import BaseModel
from typing import Literal

class HouseCreate(BaseModel):
    group_id: str
    address: str
    lat: float
    lng: float

class HouseStatusUpdate(BaseModel):
    status: Literal["waiting", "current", "done", "skipped"]

class HouseResponse(BaseModel):
    house_id: str
    host_user_id: str
    group_id: str
    address: str
    lat: float
    lng: float
    status: str
    visit_order: int | None = None
    distance_km: float | None = None
    eta_minutes: int | None = None