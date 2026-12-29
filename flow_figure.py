"""PRISMA-ScR flow diagram for the haemophilia A scope."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "font.size": 9, "savefig.dpi": 300, "savefig.bbox": "tight"})
f = json.load(open("data/flow.json"))
r = f["by_reason"]

fig, ax = plt.subplots(figsize=(10.4, 6.2))
ax.set_xlim(0, 12.6); ax.set_ylim(0, 9.4); ax.axis("off")


def box(x, y, w, h, shade="white"):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=shade, edgecolor="black",
                           linewidth=0.9))


def centred(x, y, w, h, lines, size=9):
    box(x, y, w, h)
    ax.text(x + w / 2, y + h / 2, "\n".join(lines), ha="center", va="center",
            fontsize=size)


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=10, linewidth=0.9, color="black"))


centred(0.4, 8.0, 5.6, 1.3, [
    "Records identified from PubMed",
    "seven platform queries, 29 December 2026",
    f"hit instances n = {f['hit_instances']}"])
centred(0.4, 6.6, 5.6, 0.85,
        [f"Duplicate records removed across queries (n = {f['duplicates']})"])
centred(0.4, 5.2, 5.6, 0.85,
        [f"Unique records screened (n = {f['screened']})"])
centred(0.4, 1.9, 5.6, 0.85,
        [f"Studies included in the evidence map (n = {f['included']})"])

box(0.4, 0.3, 5.6, 1.1)
ax.text(3.2, 1.15, "Included by platform query", ha="center", fontsize=9)
ax.text(3.2, 0.78, f"AAV {f['included_by_platform'].get('AAV', 0)}     "
        f"LNP {f['included_by_platform'].get('LNP', 0)}", ha="center", fontsize=9)
ax.text(3.2, 0.48, "VLP 0     EV 0     PVNP 0     DIP 0     ISV 0",
        ha="center", fontsize=9)

# exclusion panel, left-aligned with a right-aligned count column
ex_x, ex_y, ex_w, ex_h = 6.6, 2.6, 5.8, 3.5
box(ex_x, ex_y, ex_w, ex_h, shade="0.95")
ax.text(ex_x + ex_w / 2, ex_y + ex_h - 0.33,
        f"Records excluded (n = {f['excluded']})", ha="center", fontsize=9)
items = [("Not primary research, by publication type", r["E1"]),
         ("Narrative review or commentary", r["E1b"]),
         ("No therapeutic cargo delivered", r["E2"]),
         ("Indication not haemophilia A", r["E3"]),
         ("Platform outside the seven assessed", r["E4"]),
         ("Platform term matched another entity", r["E5"])]
y = ex_y + ex_h - 0.85
for label, n in items:
    ax.text(ex_x + 0.25, y, label, ha="left", va="center", fontsize=8.6)
    ax.text(ex_x + ex_w - 0.25, y, str(n), ha="right", va="center", fontsize=8.6)
    y -= 0.47

arrow(3.2, 8.0, 3.2, 7.45)
arrow(3.2, 6.6, 3.2, 6.05)
arrow(3.2, 5.2, 3.2, 2.75)
arrow(3.2, 1.9, 3.2, 1.4)
arrow(6.0, 4.3, 6.6, 4.3)
ax.text(6.3, 4.45, "excluded", fontsize=8.6, ha="center")

fig.savefig("fig7_prisma_flow.png")
print("flow diagram written")
