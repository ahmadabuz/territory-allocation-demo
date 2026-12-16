import numpy as np
import pandas as pd
from metrics import haversine_km, score

def naive(accounts, reps):
    """hand accounts out in list order: 1st to Rep 1, 2nd to Rep 2, and so on"""
    ids = reps.rep_id.tolist()
    return [ids[i % len(ids)] for i in range(len(accounts))]

def geography(accounts, reps):
    """each account goes to the rep whose home area is closest"""
    ids = reps.rep_id.tolist()
    out = []
    for _, a in accounts.iterrows():
        d = haversine_km(a.lat, a.lon, reps.home_lat.values, reps.home_lon.values)
        out.append(ids[int(np.argmin(d))])
    return out



def balanced(accounts, reps, w_value=1.0, w_work=1.0, w_travel=1.0):
    """
    Greedy: take accounts from biggest to smallest and give each one to the
    rep with the lowest 'cost'. Cost mixes three things, each scaled to be
    comparable: value the rep would hold, workload the rep would carry,
    and distance to the account.
    """
    ids = reps.rep_id.tolist()
    n = len(ids)
    target_value = accounts.annual_value_kd.sum() / n
    target_work = accounts.workload.sum() / n
    cap = dict(zip(reps.rep_id, reps.capacity))

    value_so_far = dict.fromkeys(ids, 0.0)
    work_so_far = dict.fromkeys(ids, 0.0)
    assign = {}

    order = accounts.sort_values("annual_value_kd", ascending=False)
    for idx, a in order.iterrows():
        dists = haversine_km(a.lat, a.lon, reps.home_lat.values, reps.home_lon.values)
        dist_scale = dists.max() if dists.max() > 0 else 1

        best, best_cost = None, float("inf")
        for i, r in enumerate(ids):
            if work_so_far[r] + a.workload > cap[r]:
                continue  # this rep is full
            cost = (w_value * (value_so_far[r] + a.annual_value_kd) / target_value
                    + w_work * (work_so_far[r] + a.workload) / target_work
                    + w_travel * dists[i] / dist_scale)
            if cost < best_cost:
                best, best_cost = r, cost

        if best is None:  # everyone full: fall back to the least busy rep
            best = min(ids, key=lambda r: work_so_far[r])

        assign[idx] = best
        value_so_far[best] += a.annual_value_kd
        work_so_far[best] += a.workload

    return [assign[i] for i in accounts.index]








if __name__ == "__main__":
    accounts = pd.read_csv("accounts.csv")
    reps = pd.read_csv("reps.csv")

    methods = {"Naive": naive, "Geography": geography, "Balanced": balanced}

    rows = {}
    for name, fn in methods.items():
        metrics, per_rep = score(accounts, reps, fn(accounts, reps))
        rows[name] = metrics
        print(f"\n--- {name} ---")
        print(per_rep.round(0))

    print("\n=== Comparison ===")
    print(pd.DataFrame(rows).round(1))