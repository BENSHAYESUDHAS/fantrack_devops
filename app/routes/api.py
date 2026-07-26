from fastapi import APIRouter
from app.fastf1_service import (
    get_driver_standings,
    get_lap_times,
    get_fastest_lap
)

router = APIRouter()

@router.get("/standings")
def standings():
    return {"data": get_driver_standings()}


@router.get("/laps")
def laps():
    return {"data": get_lap_times()}


@router.get("/fastest-lap")
def fastest_lap():
    return get_fastest_lap()