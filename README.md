# Territory Allocation Demo

Does it matter how a sales manager divides clients among reps? This demo splits
80 made-up accounts among 5 reps in three ways and compares the results.

> All data is synthetic and the numbers are illustrative.

![Comparison of the three methods](images/overview1.png)
![Comparison of the three methods](images/overview2.png)

**Live demo:** [https://your-app-name.streamlit.app](https://territory-allocation-demo-4eerrxmjnnmvviqqulnwjl.streamlit.app/)

## The idea
The team and the clients stay the same in every method. Only the split changes.
This tool compares three ways of dividing the accounts.

## The data
The 80 accounts are invented. Each one has a yearly value, a monthly workload
(visits or calls), and a location placed around Kuwait's governorates: Capital,
Hawalli, Farwaniya, Ahmadi, Jahra, and Mubarak Al-Kabeer. Coordinates are
approximate. The 5 reps have the same capacity, and each is based in a different
governorate. `generate_data.py` creates everything, and it uses a fixed seed, so
the numbers are the same every time you run it.

## The three methods
- **Naive:** accounts are handed out in list order.
- **Geography:** each account goes to the rep with the nearest home area.
- **Balanced:** biggest accounts first, each to the rep who can take it with the
  least imbalance in value, workload, and travel. Sliders set how much each of
  the three matters.

## Results (default weights)
| | Naive | Geography | Balanced |
|---|---|---|---|
| Value gap | 61% | 129.6% | 18.5% |
| Workload gap | 18.2% | 39.1% | 9.1% |
| Travel (km/month) | 15,496 | 2,448 | 4,136 |

Gap = richest rep minus poorest rep, as a percentage of the average. Lower is
better in every row.

Geography drives the least but leaves one rep with far richer clients than the
others. Balanced drives a bit more and gives a much fairer split.


## Who covers which accounts
Each dot is a client, the color is the rep, and the size is the account value.

**Naive:** clients are scattered, so reps drive across the whole country.

![Naive allocation map](images/Naive.png)

**Geography:** each rep has a compact area, so driving is lowest. But the
busiest areas hold the biggest clients, so one rep ends up with far more value
than the others.

![Geography allocation map](images/Geography.png)

**Balanced:** areas stay fairly compact, and the portfolios are even.

![Balanced allocation map](images/Balanced.png)


## Run it
- pip install -r requirements.txt
- python generate_data.py
- streamlit run app.py
- sweep.py : tests different slider weights to find the default settings (3 / 1 / 1)

