"""Evidence identified by route. Left, furthest stage reached for haemophilia A.
Right, which evidence types were identified. Greyscale-safe: every distinction
carried twice, by shade and by hatch or glyph.

Revision, December 2026. In vivo lentiviral vectors added as a route. The
any-indication series is removed from panel a: those bars rested on cited
exemplars from pools that were not screened, and a convenience sample should
not be rendered as an ordinal stage beside a screened one.
"""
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
platforms = ["AAV vectors", "In vivo lentiviral vectors", "Lipid nanoparticles",
             "Virus-like particles", "Extracellular vesicles",
             "Plant virus nanoparticles", "Defective interfering particles",
             "Insect-specific viruses"]
haemA = [5, 2, 2, 0, 2, 0, 0, 0]

checks = ["FVIII cargo loaded", "Functional FVIII secreted", "Delivery to LSECs",
          "Human FVIII expression", "Registered trial", "Repeat-dose immunogenicity",
          "Haemophilia A cost of goods"]
# 1 = identified, 0 = not identified, -1 = not scored
grid = [
    [1, 1, 0, 1, 1, 1, 0],        # AAV: hepatocyte, not LSEC
    [1, 1, 1, 0, 0, 0, 0],        # in vivo LV: LSEC, NHP; registrations are ex vivo, not in vivo
    [1, 1, 1, 0, 0, 1, 0],        # LNP
    [0, 0, 0, 0, 0, 0, 0],        # VLP
    [1, 0, 0, 0, 0, 0, 0],        # EV: PEV-LS@FVIII protein cargo, joint-targeted
    [0, 0, 0, 0, 0, 0, 0],        # PVNP
    [-1, -1, -1, -1, -1, -1, -1], # DIP
    [-1, -1, -1, -1, -1, -1, -1], # ISV
]

fig, (axL, axR) = plt.subplots(
    1, 2, figsize=(14.4, 5.2), gridspec_kw={"width_ratios": [1.0, 1.1]})

# ---- left panel: furthest stage reached for haemophilia A
h = 0.46
for i, s in enumerate(haemA):
    y = len(platforms) - 1 - i
    axL.barh(y, s, height=h, color=DARK, edgecolor="black", linewidth=0.8)

# non-human primate marker on the lentiviral bar
y_lv = len(platforms) - 1 - 1
axL.plot(haemA[1], y_lv, marker="s", color="black", markersize=6,
         clip_on=False, zorder=5)
axL.annotate("mice, dogs, non-human primates", xy=(haemA[1], y_lv),
             xytext=(haemA[1] + 0.22, y_lv), fontsize=8.5, va="center")

# EV bar: protein cargo to a joint, not circulating FVIII
y_ev = len(platforms) - 1 - 4
axL.plot(haemA[4], y_ev, marker="D", color="black", markersize=5,
         clip_on=False, zorder=5)
axL.annotate("FVIII protein to a joint, not circulating FVIII", xy=(haemA[4], y_ev),
             xytext=(haemA[4] + 0.22, y_ev), fontsize=8.5, va="center")

# hybrid flag on the LNP bar
y_lnp = len(platforms) - 1 - 2
axL.plot(haemA[2], y_lnp, marker="v", color="black", markersize=6,
         clip_on=False, zorder=5)
axL.annotate("part hybrid with AAV", xy=(haemA[2], y_lnp),
             xytext=(haemA[2] + 0.22, y_lnp), fontsize=8.5, va="center")

# open circles mark adjacent evidence that does not qualify for the score
# EV: intrinsic haemostatic activity and non-FVIII vesicle cargo
# DIP: antiviral interference, a different evidence class
# ISV: vaccine and chimeric-virus literature, not cargo delivery
for idx in (6, 7):
    y = len(platforms) - 1 - idx
    axL.plot(0.06, y, marker="o", markerfacecolor="white",
             markeredgecolor="black", markersize=7, markeredgewidth=0.9,
             linestyle="none", zorder=6, clip_on=False)

axL.set_yticks(range(len(platforms)))
axL.set_yticklabels(platforms[::-1])
axL.set_xticks(range(len(stages)))
axL.set_xticklabels(stages, fontsize=9)
axL.set_xlabel("Furthest stage of evidence identified for haemophilia A")
axL.set_xlim(0, 5.2)
axL.set_title("a. Stage reached", fontsize=11, loc="left")
axL.grid(axis="x", color="0.85", linewidth=0.6)
axL.set_axisbelow(True)
for sp in ("top", "right"):
    axL.spines[sp].set_visible(False)
axL.legend(handles=[
    Patch(facecolor=DARK, edgecolor="black", label="Haemophilia A (screened)"),
    Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor="black",
           markersize=7, linestyle="none", label="Adjacent evidence, not scored")],
    loc="lower right", frameon=False, fontsize=8.5,
    bbox_to_anchor=(1.0, -0.02))

# ---- right panel: which evidence types were identified
for i, row in enumerate(grid):
    y = len(platforms) - 1 - i
    for j, v in enumerate(row):
        if v == 1:
            face, hatch, glyph = DARK, None, ""
        elif v == 0:
            face, hatch, glyph = "white", None, "\u2013"
        else:
            face, hatch, glyph = LIGHT, "xx", ""
        axR.add_patch(Rectangle((j - 0.42, y - 0.30), 0.84, 0.60,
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
    loc="upper center", bbox_to_anchor=(0.5, -0.42), ncol=3,
    frameon=False, fontsize=8.5)

fig.savefig("fig_gapmap.png")
plt.close(fig)
print("written fig_gapmap.png")
