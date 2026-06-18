import math

def haversine(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    R = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lng2 - lng1)
    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def sort_by_distance(current_lat: float, current_lng: float, houses: list[dict]) -> list[dict]:
    return sorted(houses, key=lambda h: haversine(current_lat, current_lng, h["lat"], h["lng"]))

def estimate_arrival_minutes(distance_km: float, avg_speed_kmh: float = 30) -> int:
    if distance_km <= 0:
        return 0
    return max(1, round((distance_km / avg_speed_kmh) * 60))