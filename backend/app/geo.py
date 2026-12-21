from fastapi import HTTPException
from sqlalchemy import and_, case, func, or_, select

from .models import StoreBranch


def locality_radius_filter(db, locality_id, radius_km: int):
    """Return a distance predicate around the geocoded branch centroid of a locality."""
    latitude, longitude = db.execute(
        select(func.avg(StoreBranch.latitude), func.avg(StoreBranch.longitude)).where(
            StoreBranch.locality_id == locality_id,
            StoreBranch.active.is_(True),
            StoreBranch.latitude.is_not(None),
            StoreBranch.longitude.is_not(None),
        )
    ).one()
    if latitude is None or longitude is None:
        raise HTTPException(
            status_code=422,
            detail="Radius search is unavailable because this locality has no geocoded branches",
        )
    lat = func.radians(StoreBranch.latitude)
    lon = func.radians(StoreBranch.longitude)
    center_lat = func.radians(float(latitude))
    center_lon = func.radians(float(longitude))
    cosine = (
        func.cos(center_lat) * func.cos(lat) * func.cos(lon - center_lon)
        + func.sin(center_lat) * func.sin(lat)
    )
    clamped_cosine = case((cosine > 1.0, 1.0), (cosine < -1.0, -1.0), else_=cosine)
    distance_km = 6371.0088 * func.acos(clamped_cosine)
    nearby = and_(
        StoreBranch.latitude.is_not(None),
        StoreBranch.longitude.is_not(None),
        distance_km <= radius_km,
    )
    # Keep every branch in the selected locality, even when its own pin is missing.
    return or_(StoreBranch.locality_id == locality_id, nearby)
