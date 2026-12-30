"""PRISMA-ScR flow diagram for the haemophilia A scope.

Two identification strands. The first is the seven platform queries run at
first pass. The second is the in vivo lentiviral query added at revision,
after that platform was found to meet the inclusion rule used throughout.
One record appears in both strands: it was retrieved by the AAV query at
first pass and excluded as a platform outside the scope assessed, and it is
included here.
"""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "font.size": 9, "savefig.dpi": 300, "savefig.bbox": "tight"})
f = json.load(open("data/flow.json"))
r = f["by_reason"]
a, b, c = f["strand_primary"], f["strand_lentiviral"], f["strand_peer_review"]

fig, ax = plt.subplots(figsize=(11.6, 7.0))
ax.set_xlim(0, 13.4)
ax.set_ylim(0, 10.6)
ax.axis("off")


def box(x, y, w, h, shade="white", dashed=False):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=shade, edgecolor="black",
                           linewidth=0.9,
                           linestyle=(0, (4, 2)) if dashed else "solid"))


def centred(x, y, w, h, lines, size=9, shade="white", dashed=False):
    box(x, y, w, h, shade, dashed)
    ax.text(x + w / 2, y + h / 2, "\n".join(lines), ha="center", va="center",
            fontsize=size)


def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=10, linewidth=0.9, color="black"))


# ---- identification, two strands
centred(0.3, 9.1, 3.5, 1.3, [
    "Identified from PubMed",
    "seven platform queries",
    f"hit instances n = {a['hit_instances']}"], size=8.8)
centred(4.2, 9.1, 3.5, 1.3, [
    "Added at revision",
    "in vivo lentiviral query",
    f"records n = {b['records']}"], size=8.8, dashed=True)

centred(0.3, 7.8, 3.5, 0.8,
        [f"Duplicates removed (n = {a['duplicates']})"], size=8.8)
centred(4.2, 7.8, 3.5, 0.8,
        [f"Already in the first strand (n = {b['overlap']})"], size=8.8,
        dashed=True)

centred(0.3, 6.6, 3.5, 0.75, [f"Unique n = {a['screened']}"], size=8.8)
centred(4.2, 6.6, 3.5, 0.75, [f"New unique n = {b['new_unique']}"], size=8.8,
        dashed=True)

# ---- combined screening
centred(0.3, 5.1, 7.4, 0.9,
        [f"Unique records screened (n = {f['screened']})",
         "one reviewer, no independent duplicate screening"], size=8.8)
centred(8.2, 1.25, 5.0, 1.05, [
    "Identified from peer review",
    f"absent from both databases (n = {c['records']})",
    "meets the eligibility criteria"], size=8.8, dashed=True)

centred(0.3, 2.1, 7.4, 0.9,
        [f"Studies meeting the eligibility criteria (n = {f['included']})"],
        size=8.8)

box(0.3, 0.4, 7.4, 1.35)
ax.text(4.0, 1.5, "Included by platform query", ha="center", fontsize=8.8)
inc = f["included_by_platform"]
ax.text(4.0, 1.12, f"AAV {inc['AAV']}      in vivo LV {inc['LV']}      "
                   f"LNP {inc['LNP']}      EV {inc['EV']}", ha="center", fontsize=8.8)
ax.text(4.0, 0.72, "VLP 0      PVNP 0      DIP 0      ISV 0",
        ha="center", fontsize=8.8)

# ---- exclusion panel
ex_x, ex_y, ex_w, ex_h = 8.2, 3.35, 5.0, 3.55
box(ex_x, ex_y, ex_w, ex_h, shade="0.95")
ax.text(ex_x + ex_w / 2, ex_y + ex_h - 0.33,
        f"Records excluded (n = {f['excluded']})", ha="center", fontsize=8.8)
items = [("Not primary research, by publication type", r["E1"]),
         ("Narrative review or commentary", r["E1b"]),
         ("Ex vivo cell therapy or in vitro production", r["E6"]),
         ("No FVIII cargo delivered", r["E2"]),
         ("Indication not haemophilia A", r["E3"]),
         ("Platform outside the scope assessed", r["E4"]),
         ("Platform term matched another entity", r["E5"])]
y = ex_y + ex_h - 0.85
for label, n in items:
    ax.text(ex_x + 0.22, y, label, ha="left", va="center", fontsize=8.2)
    ax.text(ex_x + ex_w - 0.22, y, str(n), ha="right", va="center", fontsize=8.2)
    y -= 0.42

ax.text(ex_x, ex_y - 0.42,
        "One record counted under \u201cplatform outside the scope\u201d at first pass\n"
        "is included here: the lentiviral study in non-human primates.",
        ha="left", va="center", fontsize=7.8, style="italic")

arrow(2.05, 9.1, 2.05, 8.65)
arrow(5.95, 9.1, 5.95, 8.65)
arrow(2.05, 7.8, 2.05, 7.4)
arrow(5.95, 7.8, 5.95, 7.4)
arrow(2.05, 6.6, 2.05, 6.05)
arrow(5.95, 6.6, 5.95, 6.05)
arrow(4.0, 5.1, 4.0, 3.05)
arrow(4.0, 2.1, 4.0, 1.78)
arrow(8.2, 1.95, 7.7, 2.4)
arrow(7.7, 4.75, 8.2, 4.75)
ax.text(7.95, 4.9, "excluded", fontsize=8.2, ha="center")

fig.savefig("fig7_prisma_flow.png")
plt.close(fig)
print("flow diagram written")
