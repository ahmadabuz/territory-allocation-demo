import numpy as np
import pandas as pd

rng = np.random.default_rng(42)  # fixed seed so results are repeatable

# APPROXIMATE centres of Kuwait's governorates (lat, lon)
GOVERNORATES = {
    "Capital":           (29.3759, 47.9774),
    "Hawalli":           (29.3328, 48.0286),
    "Farwaniya":         (29.2775, 47.9585),
    "Ahmadi":            (29.0769, 48.0838),
    "Jahra":             (29.3375, 47.6581),
    "Mubarak Al-Kabeer": (29.2120, 48.0600),
}

N_ACCOUNTS = 80
N_REPS = 5

def make_accounts(n=N_ACCOUNTS):
    names = list(GOVERNORATES)
    # some areas have more clients than others, like a real market
    weights = [0.25, 0.22, 0.18, 0.12, 0.13, 0.10]
    gov = rng.choice(names, size=n, p=weights)

    lat = [GOVERNORATES[g][0] + rng.normal(0, 0.02) for g in gov]
    lon = [GOVERNORATES[g][1] + rng.normal(0, 0.02) for g in gov]

    # a few big clients, many small ones (lognormal gives that shape)
    value = rng.lognormal(mean=10.5, sigma=0.8, size=n).round(-2)
    # visits or calls needed per month
    workload = rng.integers(1, 9, size=n)

    return pd.DataFrame({
        "account_id": [f"ACC-{i+1:03d}" for i in range(n)],
        "governorate": gov,
        "lat": lat,
        "lon": lon,
        "annual_value_kd": value,
        "workload": workload,
    })

def make_reps(n=N_REPS):
    homes = list(GOVERNORATES)[:n]
    return pd.DataFrame({
        "rep_id": [f"Rep {i+1}" for i in range(n)],
        "home_area": homes,
        "home_lat": [GOVERNORATES[h][0] for h in homes],
        "home_lon": [GOVERNORATES[h][1] for h in homes],
        "capacity": 100,  # same monthly capacity for every rep
    })

if __name__ == "__main__":
    accounts, reps = make_accounts(), make_reps()
    accounts.to_csv("accounts.csv", index=False)
    reps.to_csv("reps.csv", index=False)
    print(accounts.head())
    print("Total value (KD):", accounts.annual_value_kd.sum())
    print("Total workload:", accounts.workload.sum())