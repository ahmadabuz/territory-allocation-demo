# Territory Allocation Demo

**Same team, same 80 accounts: the value gap between the richest and poorest rep
falls from 61% to 18.5%, and driving drops 73%, from allocation alone.**

> All data is synthetic and the numbers are illustrative.

## The idea
How a sales manager splits clients among reps changes fairness, workload, and
travel, even though the team and the clients are the same. This tool compares
three ways of splitting them.

## The three methods
- **Naive:** accounts handed out in list order.
- **Geography:** each account goes to the rep with the nearest home area.
- **Balanced:** biggest accounts first, each to the rep for whom taking it keeps
  value, workload, and travel most even. Sliders set how much each matters.

## Results (default weights)
| | Naive | Geography | Balanced |
|---|---|---|---|
| Value gap | 61% | 129.6% | 18.5% |
| Workload gap | 18.2% | 39.1% | 9.1% |
| Travel (km/month) | 15,496 | 2,448 | 4,136 |

## Run it
- pip install -r requirements.txt
- python generate_data.py
- streamlit run app.py
- sweep.py tests different slider weights to find the default settings (3 / 1 / 1)
