import numpy as np
import pandas as pd

def haversine_km(lat1, lon1, lat2, lon2):
    """Straight-line distance in km between two points on Earth."""
    R = 6371
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    a = (np.sin((lat2 - lat1) / 2) ** 2
         + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2)
    return 2 * R * np.arcsin(np.sqrt(a))

def score(accounts, reps, assignment):
    """
    accounts:   DataFrame from accounts.csv
    reps:       DataFrame from reps.csv
    assignment: list/Series with one rep_id per account (same order as accounts)
    """
    df = accounts.copy()
    df["rep_id"] = list(assignment)
    df = df.merge(reps[["rep_id", "home_lat", "home_lon"]], on="rep_id")

    # distance from each account to its rep's home area, per visit
    df["dist_km"] = haversine_km(df.lat, df.lon, df.home_lat, df.home_lon)
    # monthly travel = distance x visits per month x 2 (return trip)
    df["travel_km"] = df.dist_km * df.workload * 2

    per_rep = df.groupby("rep_id").agg(
        value=("annual_value_kd", "sum"),
        workload=("workload", "sum"),
        travel_km=("travel_km", "sum"),
        accounts=("account_id", "count"),
    ).reindex(reps.rep_id).fillna(0)

    metrics = {
        "value_gap_pct": (per_rep.value.max() - per_rep.value.min())
                         / per_rep.value.mean() * 100,
        "workload_gap_pct": (per_rep.workload.max() - per_rep.workload.min())
                            / per_rep.workload.mean() * 100,
        "total_travel_km": per_rep.travel_km.sum(),
    }
    return metrics, per_rep

if __name__ == "__main__":
    accounts = pd.read_csv("accounts.csv")
    reps = pd.read_csv("reps.csv")

    # quick test: random assignment
    rng = np.random.default_rng(0)
    random_assign = rng.choice(reps.rep_id, size=len(accounts))
    m, per_rep = score(accounts, reps, random_assign)
    print(per_rep.round(0))
    print({k: round(v, 1) for k, v in m.items()})