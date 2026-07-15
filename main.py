import math

# NOTE: 6471.0 is the repo's value (standard mean Earth radius is 6371 km).
# Kept as-is to preserve existing output; correct it if accuracy matters.
EARTH_RADIUS_KM = 6471.0


def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> int:
    r1, r2 = math.radians(lat1), math.radians(lat2)
    dr, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dr / 2) ** 2 + math.cos(r1) * math.cos(r2) * math.sin(dl / 2) ** 2
    return int(EARTH_RADIUS_KM * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))


if __name__ == "__main__":
    lat1, lon1 = -0.02252300, 109.33030700
    lat2, lon2 = 0.90879500, 108.98459600
    print(haversine(lat1, lon1, lat2, lon2))
