"""Figure 4: two-panel evidence-gap map. Left, furthest stage reached.
Right, which evidence types are missing. Greyscale-safe: every distinction
carried twice, by shade and by hatch or glyph."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
from matplotlib.lines import Line2D

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["DejaVu Serif"], "font.size": 10,
    "axes.edgecolor": "black", "axes.linewidth": 0.8,
    "savefig.dpi": 300, "savefig.bbox": "tight",
})
LIGHT, DARK, MID = "#c8c8c8", "#4d4d4d", "#8c8c8c"

stages = ["No\nevidence", "In vitro", "Animal\nmodel", "Early\nclinical",
          "Approved,\nother use", "Approved,\nhaem A"]
platforms = ["AAV vectors", "Lipid nanoparticles", "Virus-like particles",
             "Extracellular vesicles", "Plant virus nanoparticles",
             "Defective interfering particles", "Insect-specific viruses"]
general = [5, 4, 3, 2, 2, 0, 0]
haemA   = [5, 2, 0, 0, 0, 0, 0]

# evidence types; 1 = identified, 0 = not identified, -1 = not scored
checks = ["FVIII cargo loaded", "Functional FVIII secreted", "Delivery to LSECs",
          "Human FVIII expression", "Registered trial", "Repeat-dose immunogenicity",
          "Haemophilia A cost of goods"]
grid = [
    [1, 1, 0, 1, 1, 1, 0],             # AAV: hepatocyte, not LSEC
    [1, 1, 1, 0, 0, 1, 0],             # LNP: LSEC correction, Chen 2024
    [0, 0, 0, 0, 0, 0, 0],             # VLP
    [0, 0, 0, 0, 0, 0, 0],             # EV
    [0, 0, 0, 0, 0, 0, 0],             # PVNP
    [-1, -1, -1, -1, -1, -1, -1],      # DIP
    [-1, -1, -1, -1, -1, -1, -1],      # ISV
]

fig, (axL, axR) = plt.subplots(
    1, 2, figsize=(14.4, 4.8), gridspec_kw={"width_ratios": [1.0, 1.1]})

# ---- left panel: furthest stage reached
h = 0.34
for i, (g, s) in enumerate(zip(general, haemA)):
    y = len(platforms) - 1 - i
    axL.barh(y + h / 2, g, height=h, color=LIGHT, edgecolor="black",
             hatch="//", linewidth=0.8)
    axL.barh(y - h / 2, s, height=h, color=DARK, edgecolor="black", linewidth=0.8)
# hybrid flag on the LNP haemophilia A bar
y_lnp = len(platforms) - 1 - 1
axL.plot(haemA[1], y_lnp - h / 2, marker="v", color="black", markersize=6,
         clip_on=False, zorder=5)
axL.annotate("part hybrid with AAV", xy=(haemA[1], y_lnp - h / 2),
             xytext=(haemA[1] + 0.22, y_lnp - h / 2), fontsize=8.5, va="center")
# open circles mark adjacent evidence that does not qualify for the score
# EV: intrinsic haemostatic activity in a haemophilia A model (Zhang 2022)
# DIP: antiviral interference, which is a different evidence class
# ISV: vaccine and chimeric-virus literature, which is not cargo delivery
for idx, band in ((3, -1), (5, 1), (6, 1)):
    y = len(platforms) - 1 - idx
    axL.plot(0.06, y + band * h / 2, marker="o", markerfacecolor="white",
             markeredgecolor="black", markersize=7, markeredgewidth=0.9,
             linestyle="none", zorder=6, clip_on=False)

axL.set_yticks(range(len(platforms)))
axL.set_yticklabels(platforms[::-1])
axL.set_xticks(range(len(stages)))
axL.set_xticklabels(stages, fontsize=9)
axL.set_xlabel("Furthest stage of evidence reached")
axL.set_xlim(0, 5.2)
axL.set_title("a. Stage reached", fontsize=11, loc="left")
axL.grid(axis="x", color="0.85", linewidth=0.6)
axL.set_axisbelow(True)
for sp in ("top", "right"):
    axL.spines[sp].set_visible(False)
axL.legend(handles=[
    Patch(facecolor=LIGHT, edgecolor="black", hatch="//",
          label="Any indication (exemplar, unscreened)"),
    Patch(facecolor=DARK, edgecolor="black", label="Haemophilia A (screened)"),
    Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor="black",
           markersize=7, linestyle="none", label="Adjacent evidence, not scored")],
    loc="lower right", frameon=False, fontsize=8.5,
    bbox_to_anchor=(1.0, -0.02))

# ---- right panel: which evidence types are missing
for i, row in enumerate(grid):
    y = len(platforms) - 1 - i
    for j, v in enumerate(row):
        if v == 1:
            face, hatch, glyph = DARK, None, ""
        elif v == 0:
            face, hatch, glyph = "white", None, "\u2013"
        else:
            face, hatch, glyph = LIGHT, "xx", ""
        axR.add_patch(Rectangle((j - 0.42, y - 0.34), 0.84, 0.68,
                                facecolor=face, edgecolor="black",
                                hatch=hatch, linewidth=0.8))
        if glyph:
            axR.text(j, y, glyph, ha="center", va="center", fontsize=12)
axR.set_xlim(-0.6, len(checks) - 0.4)
axR.set_ylim(-0.6, len(platforms) - 0.4)
axR.set_xticks(range(len(checks)))
axR.set_xticklabels(checks, fontsize=8.5, rotation=32, ha="right",
                    rotation_mode="anchor")
axR.set_yticks([])
axR.set_xlabel("Evidence type")
axR.set_title("b. Evidence identified", fontsize=11, loc="left")
for sp in ("top", "right", "left", "bottom"):
    axR.spines[sp].set_visible(False)
axR.legend(handles=[
    Patch(facecolor=DARK, edgecolor="black", label="Identified"),
    Patch(facecolor="white", edgecolor="black", label="Not identified (\u2013)"),
    Patch(facecolor=LIGHT, edgecolor="black", hatch="xx", label="Not scored")],
    loc="upper center", bbox_to_anchor=(0.5, -0.46), ncol=3,
    frameon=False, fontsize=8.5)

fig.savefig("fig_gapmap.png")
plt.close(fig)
print("written fig_gapmap.png")
