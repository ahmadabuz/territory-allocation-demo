import pandas as pd
from allocation import balanced
from metrics import score

accounts = pd.read_csv("accounts.csv")
reps = pd.read_csv("reps.csv")

rows = []
for w_value in [1, 3, 5]:
    for w_travel in [0, 0.25, 0.5, 1]:
        assign = balanced(accounts, reps, w_value=w_value, w_travel=w_travel)
        m, _ = score(accounts, reps, assign)
        rows.append({"w_value": w_value, "w_travel": w_travel,
                     **{k: round(v, 1) for k, v in m.items()}})

print(pd.DataFrame(rows).to_string(index=False))