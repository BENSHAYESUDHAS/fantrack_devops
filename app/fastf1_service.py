import fastf1
from app.config import DEFAULT_YEAR, DEFAULT_GP

def get_session(year=DEFAULT_YEAR, gp=DEFAULT_GP, session_type='R'):
    session = fastf1.get_session(year, gp, session_type)
    session.load()
    return session


def get_driver_standings(year=DEFAULT_YEAR):
    # FastF1 doesn't directly provide standings → simulate
    session = get_session(year)
    results = session.results

    standings = []
    for _, row in results.iterrows():
        standings.append({
            "driver": row["FullName"],
            "team": row["TeamName"],
            "position": int(row["Position"])
        })

    return standings


def get_lap_times(year=DEFAULT_YEAR, gp=DEFAULT_GP):
    session = get_session(year, gp)
    laps = session.laps

    data = []
    for _, lap in laps.iterrows():
        if lap["LapTime"] is not None:
            data.append({
                "driver": lap["Driver"],
                "lap": int(lap["LapNumber"]),
                "time": str(lap["LapTime"])
            })

    return data[:50]  # limit for performance


def get_fastest_lap(year=DEFAULT_YEAR, gp=DEFAULT_GP):
    session = get_session(year, gp)
    fastest = session.laps.pick_fastest()

    return {
        "driver": fastest["Driver"],
        "lap_time": str(fastest["LapTime"])
    }