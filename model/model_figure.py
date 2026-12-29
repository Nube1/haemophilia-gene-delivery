"""Figure 5: what an alternative platform would have to cost."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from cost_threshold import mvbp_one_time, max_dose_price

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "font.size": 10, "savefig.dpi": 300, "savefig.bbox": "tight"})

COSTS = [100_000, 200_000, 300_000, 400_000]
STYLES = [(":", "#4d4d4d", "o"), ("-.", "#8c8c8c", "s"),
          ("--", "#4d4d4d", "^"), ("-", "black", "D")]

fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4.2))

years = np.linspace(1, 20, 60)
for c, (ls, col, mk) in zip(COSTS, STYLES):
    a.plot(years, [mvbp_one_time(c, hazard=1.0 / y) / 1e6 for y in years],
           linestyle=ls, color=col, linewidth=1.6,
           marker=mk, markevery=12, markersize=5, markerfacecolor="white",
           label=f"{c // 1000}k per year")
a.set_xlabel("Mean years before return to prophylaxis")
a.set_ylabel("Maximum value-based price (EUR million)")
a.set_title("A. One-time therapy", fontsize=10, loc="left")
a.grid(color="0.88", linewidth=0.6)
a.set_axisbelow(True)
for sp in ("top", "right"):
    a.spines[sp].set_visible(False)

doses = np.array([4, 6, 12, 26, 52])
for c, (ls, col, mk) in zip(COSTS, STYLES):
    b.plot(doses, [max_dose_price(c, n) / 1000 for n in doses],
           linestyle=ls, color=col, linewidth=1.6,
           marker=mk, markersize=5, markerfacecolor="white",
           label=f"{c // 1000}k per year")
b.set_yscale("log")
b.set_xlabel("Doses per year")
b.set_ylabel("Maximum price per dose (EUR thousand)")
b.set_title("B. Redosable platform", fontsize=10, loc="left")
b.set_xticks(doses)
b.grid(color="0.88", linewidth=0.6, which="both")
b.set_axisbelow(True)
for sp in ("top", "right"):
    b.spines[sp].set_visible(False)
b.legend(title="Standard of care", frameon=False, fontsize=9,
         title_fontsize=9, loc="upper right")

fig.savefig(os.path.join(os.path.dirname(__file__), "..",
                         "fig5_cost_thresholds.png"))
print("figure 5 written")
