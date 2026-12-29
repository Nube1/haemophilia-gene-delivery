"""Figures for 'Beyond AAV'. Greyscale-safe: every distinction carried twice,
by shade and by hatch or line style."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "font.size": 11,
    "axes.edgecolor": "black",
    "axes.linewidth": 0.8,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})

LIGHT, DARK, MID = "#c8c8c8", "#4d4d4d", "#8c8c8c"

# ---------------------------------------------------------------- Figure 1
stages = ["No\nevidence", "In vitro", "Animal\nmodel", "Early\nclinical",
          "Approved,\nother use", "Approved,\nhaemophilia A"]
platforms = ["AAV vectors", "Lipid nanoparticles", "Virus-like particles",
             "Extracellular vesicles", "Plant virus nanoparticles",
             "Defective interfering particles", "Insect-specific viruses"]
general = [5, 4, 3, 2, 2, 1, 0]   # ISV: vaccine evidence is not delivery evidence
haemA = [5, 2, 0, 0, 0, 0, 0]   # screened: see data/pubmed_counts.csv

fig, ax = plt.subplots(figsize=(10, 4.6))
h = 0.34
for i, (g, s) in enumerate(zip(general, haemA)):
    y = len(platforms) - 1 - i
    ax.barh(y + h / 2, g, height=h, color=LIGHT, edgecolor="black",
            hatch="//", linewidth=0.8)
    ax.barh(y - h / 2, s, height=h, color=DARK, edgecolor="black", linewidth=0.8)
ax.set_yticks(range(len(platforms)))
ax.set_yticklabels(platforms[::-1])
ax.set_xticks(range(len(stages)))
ax.set_xticklabels(stages)
ax.set_xlabel("Furthest stage of evidence reached")
ax.set_xlim(0, 5.2)
ax.grid(axis="x", color="0.85", linewidth=0.6)
ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
ax.legend(handles=[Patch(facecolor=LIGHT, edgecolor="black", hatch="//",
                         label="Any therapeutic indication"),
                   Patch(facecolor=DARK, edgecolor="black",
                         label="Haemophilia A specifically")],
          loc="lower right", frameon=False)
fig.savefig("fig1_evidence_map.png")
plt.close(fig)

# ---------------------------------------------------------------- Figure 2
# Coding requirement of each factor VIII construct against the AAV limit.
labels = ["Full-length factor VIII\ncoding sequence",
          "B-domain-deleted factor VIII\ncoding sequence",
          "B-domain-deleted expression\ncassette as packaged"]
values = [7.056, 4.374, 4.9]
shades = [DARK, MID, LIGHT]
hatches = ["", "\\\\", "//"]

fig, ax = plt.subplots(figsize=(9, 3.4))
for i, (lab, v, c, ht) in enumerate(zip(labels, values, shades, hatches)):
    y = len(values) - 1 - i
    ax.barh(y, v, height=0.52, color=c, edgecolor="black", hatch=ht, linewidth=0.8)
    ax.text(v - 0.12, y, f"{v:.2f} kb", va="center", ha="right", fontsize=10,
            color="white" if c == DARK else "black",
            bbox=None if c == DARK else dict(facecolor="white",
                                             edgecolor="none", pad=1.2))
ax.axvline(4.7, color="black", linestyle=(0, (4, 2)), linewidth=1.4)
ax.text(4.63, 2.52, "AAV packaging limit, 4.7 kb", ha="right", fontsize=10)
ax.set_yticks(range(len(labels)))
ax.set_yticklabels(labels[::-1])
ax.set_xlabel("Nucleic acid to be delivered (kb)")
ax.set_xlim(0, 8.4)
ax.set_ylim(-0.6, 2.9)
ax.grid(axis="x", color="0.85", linewidth=0.6)
ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.savefig("fig2_cargo_capacity.png")
plt.close(fig)

# ---------------------------------------------------------------- Figure 3
# Domain architecture of mature factor VIII, residue numbering.
domains = [("A1", 1, 336, LIGHT, ""), ("a1", 337, 372, "white", "...."),
           ("A2", 373, 719, LIGHT, ""), ("a2", 720, 740, "white", "...."),
           ("B", 741, 1648, "white", "xx"), ("a3", 1649, 1689, "white", "...."),
           ("A3", 1690, 2019, LIGHT, ""), ("C1", 2020, 2172, DARK, "//"),
           ("C2", 2173, 2332, MID, "\\\\")]

fig, ax = plt.subplots(figsize=(10, 2.9))
for name, start, end, col, ht in domains:
    ax.add_patch(Rectangle((start, 0.45), end - start, 0.34, facecolor=col,
                           edgecolor="black", hatch=ht, linewidth=0.8))
    mid = (start + end) / 2
    if end - start > 90:
        ax.text(mid, 0.62, name, ha="center", va="center", fontsize=10,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    else:
        ax.text(mid, 0.88, name, ha="center", va="bottom", fontsize=8)
        ax.plot([mid, mid], [0.80, 0.87], color="black", linewidth=0.6)

ax.annotate("", xy=(741, 0.34), xytext=(1648, 0.34),
            arrowprops=dict(arrowstyle="<->", linewidth=0.9, color="black"))
ax.text(1194, 0.22, "B domain removed in the\nlicensed and clinical constructs",
        ha="center", va="top", fontsize=9)
ax.annotate("shared antigenic\nhotspot (C1)", xy=(2096, 0.82), xytext=(1760, 1.08),
            fontsize=9, ha="center",
            arrowprops=dict(arrowstyle="->", linewidth=0.8, color="black"))

ax.set_xlim(-40, 2420)
ax.set_ylim(0.0, 1.30)
ax.set_yticks([])
ax.set_xticks([1, 500, 1000, 1500, 2000, 2332])
ax.set_xlabel("Residue, mature factor VIII numbering")
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.legend(handles=[Patch(facecolor=LIGHT, edgecolor="black", label="A domains"),
                   Patch(facecolor="white", edgecolor="black", hatch="xx",
                         label="B domain"),
                   Patch(facecolor=DARK, edgecolor="black", hatch="//", label="C1"),
                   Patch(facecolor=MID, edgecolor="black", hatch="\\\\", label="C2"),
                   Patch(facecolor="white", edgecolor="black", hatch="....",
                         label="acidic linkers")],
          loc="lower center", bbox_to_anchor=(0.5, -0.52), ncol=5, frameon=False,
          fontsize=9)
fig.savefig("fig3_fviii_architecture.png")
plt.close(fig)
print("figures written")

# ---------------------------------------------------------------- Figure 4
# Mechanism-specific durability and access map. Each cell states whether the
# platform has a mechanism that addresses the cause, not whether it has been
# demonstrated for haemophilia A.
import numpy as np

rows = ["AAV vectors",
        "Lipid nanoparticles,\nmRNA route",
        "Lipid nanoparticles,\nediting route",
        "Virus-like particles,\nediting route",
        "Extracellular vesicles",
        "Plant virus\nnanoparticles"]
cols = ["Immune response\nto carrier and\ntransgene",
        "Hepatocyte\nturnover",
        "Epigenetic\nsilencing of\nthe transgene",
        "Pre-existing\nimmunity\nexcluding patients",
        "Redosing"]

# 2 = mechanism addresses the cause, 1 = conditional or partial, 0 = none stated
M = np.array([
    [0, 0, 0, 0, 0],
    [1, 2, 2, 2, 2],
    [1, 2, 1, 2, 2],
    [1, 2, 1, 1, 1],
    [1, 0, 0, 2, 1],
    [0, 0, 0, 1, 0],
])

STATE = {2: (LIGHT, "", "yes"), 1: (MID, "//", "partly"), 0: (DARK, "xx", "none")}

fig, ax = plt.subplots(figsize=(9.6, 5.0))
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        col, ht, lab = STATE[M[i, j]]
        y = M.shape[0] - 1 - i
        ax.add_patch(Rectangle((j, y), 1, 1, facecolor=col, edgecolor="black",
                               hatch=ht, linewidth=0.8))
        ax.text(j + 0.5, y + 0.5, lab, ha="center", va="center", fontsize=9,
                color="white" if M[i, j] == 0 else "black",
                bbox=None if M[i, j] == 0 else dict(facecolor="white",
                                                    edgecolor="none", pad=1.2))

ax.set_xlim(0, M.shape[1])
ax.set_ylim(0, M.shape[0])
ax.set_xticks(np.arange(M.shape[1]) + 0.5)
ax.set_xticklabels(cols, fontsize=9)
ax.set_yticks(np.arange(M.shape[0]) + 0.5)
ax.set_yticklabels(rows[::-1], fontsize=9.5)
ax.tick_params(length=0)
ax.xaxis.set_ticks_position("top")
for sp in ax.spines.values():
    sp.set_visible(False)
ax.legend(handles=[Patch(facecolor=LIGHT, edgecolor="black",
                         label="mechanism addresses the cause"),
                   Patch(facecolor=MID, edgecolor="black", hatch="//",
                         label="conditional or partial"),
                   Patch(facecolor=DARK, edgecolor="black", hatch="xx",
                         label="no stated mechanism")],
          loc="lower center", bbox_to_anchor=(0.5, -0.20), ncol=3,
          frameon=False, fontsize=9)
fig.savefig("fig4_durability_mechanisms.png")
plt.close(fig)
print("figure 4 written")
