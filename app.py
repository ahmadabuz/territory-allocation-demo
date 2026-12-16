import pandas as pd
import plotly.express as px
import streamlit as st
from allocation import naive, geography, balanced
from metrics import score

st.set_page_config(page_title="Territory Allocation Demo", layout="wide")
st.title("Same team, same accounts: how the split changes results")
st.caption("All data is synthetic and the numbers are illustrative.")

accounts = pd.read_csv("accounts.csv")
reps = pd.read_csv("reps.csv")

st.sidebar.header("Balanced method weights")
st.sidebar.caption("These sliders only affect the Balanced method. "
                   "Naive and Geography are fixed baselines for comparison.")
w_value = st.sidebar.slider("Value balance", 0.0, 5.0, 3.0, 0.25)
w_work = st.sidebar.slider("Workload balance", 0.0, 5.0, 1.0, 0.25)
w_travel = st.sidebar.slider("Less travel", 0.0, 5.0, 1.0, 0.25)

methods = {
    "Naive": naive(accounts, reps),
    "Geography": geography(accounts, reps),
    "Balanced": balanced(accounts, reps, w_value, w_work, w_travel),
}

results, tables = {}, {}
for name, assign in methods.items():
    results[name], tables[name] = score(accounts, reps, assign)

st.subheader("Comparison")
st.dataframe(pd.DataFrame(results).round(1))

# --- Portfolio value per rep (same y-axis on all three) ---
ymax = max(t.value.max() for t in tables.values()) * 1.1

cols = st.columns(3)
for col, (name, per_rep) in zip(cols, tables.items()):
    fig = px.bar(per_rep.reset_index(), x="rep_id", y="value",
                 title=f"{name}: portfolio value per rep (KD)")
    fig.update_yaxes(range=[0, ymax])
    col.plotly_chart(fig, use_container_width=True)

# --- Travel per rep ---
st.subheader("Monthly travel per rep (km)")
tmax = max(t.travel_km.max() for t in tables.values()) * 1.1
cols = st.columns(3)
for col, (name, per_rep) in zip(cols, tables.items()):
    fig = px.bar(per_rep.reset_index(), x="rep_id", y="travel_km", title=name)
    fig.update_yaxes(range=[0, tmax])
    col.plotly_chart(fig, use_container_width=True)

# --- Map ---
st.subheader("Who covers which accounts")
choice = st.radio("Method", list(methods), horizontal=True, index=2)
map_df = accounts.copy()
map_df["rep"] = methods[choice]

KUWAIT_CENTER = {"lat": 29.25, "lon": 47.95}

rep_order = reps.rep_id.tolist()

fig = px.scatter_map(
    map_df, lat="lat", lon="lon", color="rep",
    size="annual_value_kd", height=500,
    center=KUWAIT_CENTER, zoom=8.3,
    map_style="open-street-map",
    category_orders={"rep": rep_order},
)
fig.update_layout(
    map=dict(center=KUWAIT_CENTER, zoom=8.3),
    margin=dict(l=0, r=0, t=0, b=0),
)
st.plotly_chart(fig, use_container_width=True)