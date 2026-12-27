#!/usr/bin/env python3
"""Generate 4 publication-grade 300-DPI figures (PNG + PDF) for Paper 5 from verified Phase 6 JSONs.

Release layout: inputs are read from results/wave2_step2_results.json and
results/paper5_checks_results.json under the repository root, and figures are written to figures/.
Set PAPER5_STEP2_JSON / PAPER5_CHECKS_JSON / PAPER5_FIG_DIR to override these locations.
"""
import json
import os
import re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.environ.get("PAPER5_FIG_DIR", os.path.join(ROOT, "figures"))
os.makedirs(OUT_DIR, exist_ok=True)

# Load verified Phase 6 JSONs
with open(os.environ.get("PAPER5_STEP2_JSON", os.path.join(ROOT, "results", "wave2_step2_results.json"))) as f:
    raw = re.sub(r"\bInfinity\b|\bNaN\b", "null", f.read())
    w2_step2 = json.loads(raw)

with open(os.environ.get("PAPER5_CHECKS_JSON", os.path.join(ROOT, "results", "paper5_checks_results.json"))) as f:
    p5_checks = json.load(f)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.0,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.2,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.4,
    "legend.fontsize": 8.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# Colorblind-safe Okabe-Ito palette
BLUE = "#0072B2"
SKY = "#56B4E9"
VERMILION = "#D55E00"
TEAL = "#009E73"
AMBER = "#E69F00"
MAUVE = "#CC79A7"
GREY = "#595959"
LIGHT_GREY = "#D9D9D9"

def save_fig(fig, stem):
    fig.savefig(os.path.join(OUT_DIR, f"{stem}.png"), dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(OUT_DIR, f"{stem}.pdf"), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {stem}.png and {stem}.pdf")

# =============================================================================
# FIGURE 1: Unified Long-Read Phylogeny & Archaic-Pairing Scoreboard (8 loci)
# =============================================================================
def make_fig1():
    loci = [
        ("chr1:197.78Mb\n(Denisovan-pairing + SV)", 89.0, 11.0, 73.5, 26.5, 0.0, 100.0, 100.0, "100 / 100"),
        ("chr10 Block D\n(Denisovan-pairing anchor)", 20.0, 80.0, 77.5, 22.5, 0.0, 88.0, 100.0, "100 / 100"),
        ("chr18:77.97Mb (PARD6G)\n(Chimeric Denisovan-pairing)", 5.0, 87.5, 6.0, 81.5, 0.0, 3.0, 100.0, "100 / 99.5"),
        ("chr19:50.49Mb (VRK3)\n(Pure non-archaic African)", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "100 / 100"),
        ("chr5:99.49Mb\n(Pure non-archaic anchor)", 0.0, 0.0, 3.0, 0.0, 0.0, 0.0, 45.5, "100 / 97.0"),
        ("chr22:32.29Mb\n(Pan-archaic control)", 0.0, 7.0, 5.0, 1.5, 8.5, 68.0, 1.5, "100 / 97.5"),
        ("chr2:129.33Mb\n(Supporting: sub-structured)", 0.0, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, "100 / 99.5"),
        ("chr8:115.92Mb*\n(Downgraded: non-mono QC)", 11.5, 0.0, 39.5, 0.0, 100.0, 7.0, 40.5, "0 / 1 (not mono)"),
    ]
    labels = [x[0] for x in loci]
    y = np.arange(len(loci))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.6), gridspec_kw={"width_ratios": [1.55, 1.0]}, sharey=True)

    h = 0.25
    # Panel A: allSNP Denisova (inside + sister), TV Denisova (inside + sister), Neanderthal max allSNP
    all_in = np.array([x[1] for x in loci])
    all_sis = np.array([x[2] for x in loci])
    tv_in = np.array([x[3] for x in loci])
    tv_sis = np.array([x[4] for x in loci])
    nea_all = np.array([x[5] for x in loci])

    ax1.barh(y - h, all_in, height=h, color=BLUE, label="Denisova all-SNP: inside")
    ax1.barh(y - h, all_sis, left=all_in, height=h, color=SKY, label="Denisova all-SNP: exact sister")
    ax1.barh(y, tv_in, height=h, color=TEAL, label="Denisova TV-only: inside")
    ax1.barh(y, tv_sis, left=tv_in, height=h, color="#7FCDBB", label="Denisova TV-only: exact sister")
    ax1.barh(y + h, nea_all, height=h, color=VERMILION, label="Neanderthals (Altai/Vindija) all-SNP")

    # Annotate total paired % and carrier clade bootstrap
    for i, row in enumerate(loci):
        tot_all = row[1] + row[2]
        tot_tv = row[3] + row[4]
        if tot_all > 0:
            ax1.text(tot_all + 1.5, y[i] - h, f"{tot_all:.1f}%", va="center", fontsize=7.6, color="#003f66", fontweight="bold")
        if tot_tv > 0:
            ax1.text(tot_tv + 1.5, y[i], f"{tot_tv:.1f}%", va="center", fontsize=7.6, color="#005a42")
        if row[5] > 0:
            ax1.text(row[5] + 1.5, y[i] + h, f"{row[5]:.1f}%" + ("*" if i == 7 else ""), va="center", fontsize=7.6, color="#8c3b00")
        ax1.text(119.5, y[i], row[8], va="center", ha="center", fontsize=7.6,
                 color="#990000" if i == 7 else "#222222",
                 fontweight="bold" if i == 7 else "normal")

    ax1.axvline(105, color="#CCCCCC", linestyle="--", linewidth=0.8)
    ax1.text(119.5, -0.62, "Carrier Clade\nBoot % (all/TV)", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#333333")
    ax1.set_xlim(0, 134)
    ax1.set_xticks([0, 25, 50, 75, 100])
    ax1.set_xlabel("Bootstrap trees pairing archaic with carrier clade (%)")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels)
    ax1.set_ylim(7.6, -1.25)
    ax1.set_title("A. Unified Archaic-Pairing Scoreboard (200 NJ Bootstraps)", pad=12)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.48, -0.13), ncol=2, frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.4)

    # Divider lines between core vs supporting/downgraded
    for ax in (ax1, ax2):
        ax.axhline(5.5, color="#888888", linestyle=":", linewidth=1.1)

    # Panel B: Left-half vs Right-half all-SNP Denisova pairing %
    left_p = np.array([x[6] for x in loci])
    right_p = np.array([x[7] for x in loci])
    ax2.barh(y - 0.16, left_p, height=0.30, color=AMBER, label="Left half (all-SNP)")
    ax2.barh(y + 0.16, right_p, height=0.30, color=MAUVE, label="Right half (all-SNP)")
    for i in range(len(loci)):
        ax2.text(left_p[i] + 1.5, y[i] - 0.16, f"{left_p[i]:.0f}%", va="center", fontsize=7.6, color="#8a5a00")
        ax2.text(right_p[i] + 1.5, y[i] + 0.16, f"{right_p[i]:.1f}%" if right_p[i] % 1 else f"{right_p[i]:.0f}%", va="center", fontsize=7.6, color="#733457")

    # Highlight chimeric split on chr18
    ax2.annotate("Chimeric split\n(3% L vs 100% R)", xy=(100, 2.16), xytext=(45, 2.68),
                 fontsize=7.6, fontweight="bold", color="#733457",
                 arrowprops=dict(arrowstyle="->", color="#733457", lw=0.9))

    ax2.set_xlim(0, 118)
    ax2.set_xticks([0, 25, 50, 75, 100])
    ax2.set_xlabel("Half-window Denisova pairing (%)")
    ax2.set_title("B. Internal Consistency (Left vs. Right Half)", pad=12)
    ax2.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.6)

    fig.text(0.01, -0.10, "*chr8:115.92Mb carriers are non-monophyletic (+3 non-carrier leaves), so archaic 'inside' reflects nesting within a broader non-monophyletic clade.",
             fontsize=7.6, color="#555555", style="italic")
    fig.tight_layout()
    save_fig(fig, "fig1_longread_scoreboard")

# =============================================================================
# FIGURE 2: chr1:197.78Mb 1,153 bp SV (Modern + Ancient BAM) & Directionality
# =============================================================================
def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.8), gridspec_kw={"width_ratios": [1.22, 1.0]})

    # Panel A: Ancient BAM reads at hg19 chr1:197786494/197786495
    genomes = ["Altai\nDenisova", "Altai\nNeanderthal", "Vindija 33.19\nNeanderthal", "Chagyrskaya\nNeanderthal"]
    x = np.arange(len(genomes))
    ref_reads = [0, 37, 32, 30]
    ins_strong = [4, 0, 0, 0]
    ins_weak = [2, 0, 0, 0]

    w = 0.34
    ax1.bar(x - w/2, ref_reads, width=w, color=LIGHT_GREY, edgecolor="#444444", linewidth=0.8, label="Reference-spanning reads (≥10 bp each side)")
    ax1.bar(x + w/2, ins_strong, width=w, color=BLUE, edgecolor="#003f66", linewidth=0.8, label="Insertion-junction reads: strong (≥3 bp into INS)")
    ax1.bar(x + w/2, ins_weak, bottom=ins_strong, width=w, color=SKY, edgecolor="#003f66", linewidth=0.8, hatch="///", label="Insertion-junction reads: short (2 bp into INS)")

    for i in range(len(genomes)):
        ax1.text(x[i] - w/2, ref_reads[i] + 0.9, str(ref_reads[i]), ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#333333")
        tot_ins = ins_strong[i] + ins_weak[i]
        ax1.text(x[i] + w/2, tot_ins + 0.9, f"{tot_ins}\n(4+2)" if tot_ins > 0 else "0",
                 ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=BLUE if tot_ins > 0 else "#666666")

    # Depth drop callout box for Denisova + Modern SV callout
    ax1.annotate(
        "Denisova breakpoint depth:\n6× vs. 28.2× flank mean\n(0 ref reads; 4L + 2R ins reads)\nInterior & zygosity unresolved",
        xy=(0 + w/2, 9.8), xytext=(-0.38, 23.0),
        fontsize=7.8, bbox=dict(boxstyle="round,pad=0.35", facecolor="#eef6fc", edgecolor=BLUE, lw=0.9),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.0)
    )
    ax1.text(
        0.98, 0.96,
        "Modern long-read SV co-segregation:\nHPRC: 4/4 carriers vs. 0/85 (p = 4.10×10⁻⁷)\nHGSVC3: 7/7 carriers vs. 0/123 (p = 9.47×10⁻¹²)\nCombined: 11/11 vs. 0/208 (p = 9.27×10⁻¹⁹)",
        transform=ax1.transAxes, ha="right", va="top", fontsize=7.6,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#f9f9f9", edgecolor="#BBBBBB", lw=0.8)
    )

    ax1.set_xticks(x)
    ax1.set_xticklabels(genomes)
    ax1.set_ylim(0, 62)
    ax1.set_ylabel("MAPQ ≥ 25 reads at breakpoint")
    ax1.set_title("A. chr1:197.78Mb 1,153 bp SV in Modern & Archaic Genomes")
    ax1.legend(loc="upper left", bbox_to_anchor=(0.01, 0.98), frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.3)

    # Panel B: Pairwise p-distance directionality across 4 core loci
    dir_loci = ["chr1:197.78Mb\n(Denisova nested\ninside carriers)", "chr10 Block D\n(Denisova sister\nto carriers)", "chr18:77.97Mb\n(PARD6G,\nchimeric)", "chr19:50.49Mb\n(VRK3, pure\nnon-archaic)"]
    d_den_car = [0.0356, 0.0722, 0.0795, 0.4605]
    d_within = [0.0572, 0.0408, 0.0287, 0.0358]
    d_den_non = [0.3753, 0.2978, 0.2413, 0.0406]

    x2 = np.arange(len(dir_loci))
    bw = 0.25
    ax2.bar(x2 - bw, d_den_car, width=bw, color=BLUE, label="Denisova vs. carriers")
    ax2.bar(x2, d_within, width=bw, color=TEAL, label="Within carriers")
    ax2.bar(x2 + bw, d_den_non, width=bw, color=AMBER, label="Denisova vs. non-carriers")

    for i in range(len(dir_loci)):
        ax2.text(x2[i] - bw, d_den_car[i] + 0.01, f"{d_den_car[i]:.3f}", ha="center", va="bottom", fontsize=7.3, rotation=90, color="#003f66")
        ax2.text(x2[i], d_within[i] + 0.01, f"{d_within[i]:.3f}", ha="center", va="bottom", fontsize=7.3, rotation=90, color="#005a42")
        ax2.text(x2[i] + bw, d_den_non[i] + 0.01, f"{d_den_non[i]:.3f}", ha="center", va="bottom", fontsize=7.3, rotation=90, color="#8a5a00")

    ax2.set_xticks(x2)
    ax2.set_xticklabels(dir_loci, fontsize=8.0)
    ax2.set_ylim(0, 0.56)
    ax2.set_ylabel("Mean pairwise all-SNP p-distance")
    ax2.set_title("B. Denisova-to-Carrier vs. Within-Carrier Divergence")
    ax2.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.6)

    fig.tight_layout()
    save_fig(fig, "fig2_chr1_denisova_sv")

# =============================================================================
# FIGURE 3: VRK3 & PARD6G Divergence Plateaus + Recombination-Rate Context
# =============================================================================
def make_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.8), gridspec_kw={"width_ratios": [1.22, 1.0]})

    # Panel A: 5 kb sliding-window d_xy profiles from wave2_step2_results.json
    for key, label, col, marker in [
        ("chr19", "chr19:50.49Mb (VRK3) — CV=0.18, d_xy=6.80/kb", VERMILION, "o"),
        ("chr1", "chr1:197.78Mb — CV=0.49, d_xy=5.34/kb", BLUE, "s"),
        ("chr18", "chr18:77.97Mb (PARD6G) — CV=0.46, d_xy=2.82/kb", MAUVE, "^"),
    ]:
        wins = w2_step2["stretches"][key]["sliding_windows_5kb_step2500"]
        xs = np.linspace(2.5, 31.5, len(wins))
        ys = [w["d_xy_per_kb"] for w in wins]
        ax1.plot(xs, ys, marker=marker, markersize=4.8, linewidth=1.8, color=col, label=label)

    # Mark VRK3 8 missense sites along the x-axis (relative to chr19:49986743)
    vrk3_start = 49986743
    miss_pos = [(49988476, False), (49988478, True), (49994821, False), (49994881, True),
                (50000840, False), (50007605, False), (50007803, True), (50009349, True)]
    for pos, is_del in miss_pos:
        rel_kb = (pos - vrk3_start) / 1000.0
        ax1.scatter([rel_kb], [0.45], marker="v", s=34, color="#990000" if is_del else "#E69F00", zorder=5)

    ax1.text(11.0, 0.85, "▼ VRK3 8 missense variants (4 SIFT-del red, 4 tol/unscored amber)", fontsize=7.3, color="#555555")
    ax1.text(
        0.02, 0.97,
        "VRK3 functional & aDNA evidence:\n• MAGE LCL eQTL p = 5.48×10⁻⁴¹; GEUVADIS p = 2.60×10⁻³¹\n• 15/16 strict ancient Africans (back to 7,771 BP)\n• Reconciled ENCODE cCRE: NOT enriched (OR = 1.21, p = 0.50)\nPARD6G: MAGE eQTL p = 9.03×10⁻²³ (chimeric 3% L / 100% R)",
        transform=ax1.transAxes, ha="left", va="top", fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.32", facecolor="#fffaf5", edgecolor="#DDDDDD", lw=0.8)
    )

    ax1.set_xlim(0, 34)
    ax1.set_ylim(0, 13.8)
    ax1.set_xlabel("Position along 34 kb core stretch (kb)")
    ax1.set_ylabel("Carrier vs. non-carrier divergence, $d_{xy}$ (per kb)")
    ax1.set_title("A. Flat 34 kb Divergence Plateaus & Functional Targets")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=1, frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.5)

    # Panel B: Recombination-rate percentiles across all 6 core stretches + chr22 control
    rec_data = [
        ("chr19:50.49Mb\n(VRK3)", 21.3, 0.113, VERMILION),
        ("chr5:99.49Mb", 25.4, 0.143, TEAL),
        ("chr18:77.97Mb\n(PARD6G)", 26.7, 0.154, MAUVE),
        ("chr1:197.78Mb", 36.1, 0.243, BLUE),
        ("chr10 Block D", 47.5, 0.403, SKY),
        ("chr22:32.29Mb", 48.2, 0.415, AMBER),
    ]
    y2 = np.arange(len(rec_data))
    pcts = [r[1] for r in rec_data]
    rates = [r[2] for r in rec_data]
    cols = [r[3] for r in rec_data]

    ax2.axvspan(0, 25, color="#f5e6e6", alpha=0.55, label="Lowest quartile (<25th pct)")
    ax2.axvline(25, color="#b34d4d", linestyle="--", linewidth=1.0)
    ax2.axvline(50, color="#666666", linestyle=":", linewidth=1.0, label="Genome-wide median (50th pct)")

    ax2.barh(y2, pcts, height=0.55, color=cols, edgecolor="#333333", linewidth=0.7)
    for i in range(len(rec_data)):
        ax2.text(pcts[i] + 1.4, y2[i], f"{pcts[i]:.1f}% ({rates[i]:.3f} cM/Mb)", va="center", fontsize=7.8, fontweight="bold", color="#222222")

    ax2.text(
        0.98, 0.78,
        "chr22 genome-wide control (3,370 wins):\nSpearman r(recomb, div) = +0.41 to +0.55\nTop 5% div: median 1.43 vs 0.86 cM/Mb\n(7.7% in Q1; reflects BGS on mean div.,\nnot a refutation of local coldspot at VRK3)",
        transform=ax2.transAxes, ha="right", va="top", fontsize=6.9,
        bbox=dict(boxstyle="round,pad=0.32", facecolor="#f7f9fb", edgecolor="#BBBBBB", lw=0.8)
    )

    ax2.set_yticks(y2)
    ax2.set_yticklabels([r[0] for r in rec_data])
    ax2.invert_yaxis()
    ax2.set_xlim(0, 116)
    ax2.set_xlabel("Genome-wide 30 kb recombination-rate percentile (%)")
    ax2.set_title("B. Local Recombination Context (HapMap II GRCh37)")
    ax2.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.4)

    fig.tight_layout()
    save_fig(fig, "fig3_vrk3_pard6g_plateaus")

# =============================================================================
# FIGURE 4: Resolved Carrier Populations & Pairwise Co-Occurrence Heatmap
# =============================================================================
def make_fig4():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.9), gridspec_kw={"width_ratios": [1.08, 1.0]})

    # Panel A: Resolved carrier population counts across all 6 core loci (0 UNK remaining!)
    loci_short = ["chr1:197.78Mb\n(n=11)", "chr10 Block D\n(n=10)", "chr18:77.97Mb\n(PARD6G, n=11)",
                  "chr19:50.49Mb\n(VRK3, n=23)", "chr5:99.49Mb\n(n=26)", "chr22:32.29Mb\n(n=13)"]
    # Exact resolved counts (NA21309=MKK, NA21487=MKK, HG02559=ACB)
    pop_order = ["GWD", "LWK", "YRI", "ACB", "MSL", "ASW", "ESN", "MKK", "PUR (AMR*)"]
    pop_colors = {
        "GWD": "#0072B2",
        "LWK": "#56B4E9",
        "YRI": "#009E73",
        "ACB": "#332288",
        "MSL": "#88CCEE",
        "ASW": "#44AA99",
        "ESN": "#117733",
        "MKK": "#E69F00",
        "PUR (AMR*)": "#D55E00",
    }
    counts = {
        "GWD":        [0, 3, 4, 4, 8, 2],
        "LWK":        [4, 1, 1, 2, 3, 3],
        "YRI":        [0, 2, 0, 4, 3, 3],
        "ACB":        [1, 1, 2, 3, 6, 1],
        "MSL":        [1, 1, 1, 2, 3, 2],
        "ASW":        [3, 0, 1, 1, 1, 1],
        "ESN":        [1, 1, 0, 2, 0, 1],
        "MKK":        [1, 1, 1, 0, 1, 0],
        "PUR (AMR*)": [0, 0, 1, 5, 1, 0],
    }

    x = np.arange(len(loci_short))
    bottom = np.zeros(len(loci_short))
    for pop in pop_order:
        vals = np.array(counts[pop])
        ax1.bar(x, vals, bottom=bottom, width=0.58, color=pop_colors[pop], edgecolor="white", linewidth=0.5, label=pop)
        bottom += vals

    for i, tot in enumerate(bottom):
        pur = counts["PUR (AMR*)"][i]
        afr = int(tot) - pur
        lbl = f"{afr} AFR" if pur == 0 else f"{afr} AFR\n+{pur} PUR"
        ax1.text(x[i], tot + 0.5, lbl, ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#222222")

    ax1.set_xticks(x)
    ax1.set_xticklabels(loci_short, fontsize=7.8)
    ax1.set_ylim(0, 31.5)
    ax1.set_ylabel("Carrier haplotypes (out of 219 long-read haplotypes)")
    ax1.set_title("A. Resolved Carrier Populations (0 EUR/EAS/SAS/non-PUR AMR)")
    ax1.legend(ncol=3, loc="upper left", frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.4, title="Population (*African-admixed AMR)", title_fontsize=7.6)

    # Panel B: 6x6 Pairwise haplotype co-occurrence heatmap (Obs/Exp ratio, annotated with count & BH FDR)
    names = ["chr1", "Block D", "chr18", "VRK3", "chr5", "chr22"]
    label_map = {
        "chr1:197.78Mb": 0,
        "chr10 Block D": 1,
        "chr18:77.97Mb (PARD6G)": 2,
        "chr19:50.49Mb (VRK3)": 3,
        "chr5:99.49Mb": 4,
        "chr22:32.29Mb": 5,
    }
    pairs = p5_checks["checkB_carrier_cooccurrence"]["pairwise_haplotype"]
    # BH FDR across 15 pairs
    pvals = [p["fisher_p_two_sided"] for p in pairs]
    order = np.argsort(pvals)
    bh = np.ones(len(pvals))
    prev = 1.0
    for k in range(len(pvals) - 1, -1, -1):
        val = min(prev, pvals[order[k]] * len(pvals) / (k + 1))
        bh[order[k]] = min(1.0, val)
        prev = bh[order[k]]

    mat = np.full((6, 6), np.nan)
    ann = [["" for _ in range(6)] for _ in range(6)]
    for idx, p in enumerate(pairs):
        i, j = label_map[p["a"]], label_map[p["b"]]
        ratio = p["overlap_haps"] / p["expected_if_independent"]
        mat[i, j] = ratio
        mat[j, i] = ratio
        star = "*" if bh[idx] < 0.05 else ""
        txt = f"{p['overlap_haps']} ({ratio:.1f}×)\nBH={bh[idx]:.2f}{star}"
        ann[i][j] = txt
        ann[j][i] = txt

    im = ax2.imshow(mat, cmap="YlGnBu", vmin=0, vmax=4.2, aspect="equal")
    for i in range(6):
        ax2.add_patch(mpatches.Rectangle((i - 0.5, i - 0.5), 1, 1, facecolor="#EAEAEA", edgecolor="white"))
        ax2.text(i, i, "—", ha="center", va="center", color="#777777", fontsize=9)
        for j in range(6):
            if i != j:
                val = mat[i, j]
                tc = "white" if val > 2.5 else "#111111"
                fw = "bold" if (i in (4, 5) and j in (4, 5)) or (i in (0, 1) and j in (0, 1)) else "normal"
                ax2.text(j, i, ann[i][j], ha="center", va="center", fontsize=6.8, color=tc, fontweight=fw)

    ax2.set_xticks(range(6))
    ax2.set_yticks(range(6))
    ax2.set_xticklabels(names, fontsize=8.3)
    ax2.set_yticklabels(names, fontsize=8.3)
    ax2.set_title("B. Pairwise Haplotype Co-Occurrence (Obs / Exp Ratio)")
    cbar = fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04)
    cbar.set_label("Observed / expected overlap ratio", fontsize=8.2)

    fig.tight_layout()
    save_fig(fig, "fig4_carrier_populations_and_overlap")

if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("All 4 figures built cleanly!")
