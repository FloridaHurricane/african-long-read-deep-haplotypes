# Long-Read Phylogenomics Resolves Heterogeneous Deeply Diverged African Haplotypes, Including a Denisovan-Pairing Structural Variant and a Functional VRK3 Lineage

**Author:** Ryan Taylor (Independent Researcher)  
**Date:** December 2026  
**Version:** v1.0  
**Repository:** https://github.com/FloridaHurricane/african-long-read-deep-haplotypes

Fifth paper in a series on deeply diverged haplotype stretches in sub-Saharan African genomes. The manuscript, figures, supplementary tables, sensitivity checks, and build scripts are released here as open science files.

## Plain-English summary
Short-read genome scans have found stretches of DNA in sub-Saharan African populations that look much older and more diverged than the rest of the genome, but short reads can mis-phase haplotypes and often miss large insertions and deletions. This paper uses 219 haplotype-resolved long-read assemblies (HPRC and HGSVC3), four high-coverage archaic genomes (Altai Denisova and three Neanderthals), African-inclusive gene-activity datasets, and ancient sub-Saharan African genomes to re-examine six core deep stretches and two supporting loci under one scoring framework.

Instead of one uniform pattern, the long-read trees separate the six core stretches into four distinct patterns:
- **`chr1:197.78Mb` (Denisovan-pairing with a structural variant).** The 11 carriers (all African) form a single clade that pairs with Altai Denisova, and every carrier, but no non-carrier, has the same 1,153 bp insertion. Raw ancient reads show that Altai Denisova carries an insertion at the same breakpoint, while all three Neanderthals match the reference. Short ancient reads cannot resolve the interior of the insertion or whether Denisova carried it on one or both chromosome copies.
- **`chr19:50.49Mb` (*VRK3*).** A purely non-archaic African lineage inside a cell-signaling gene, with 8 protein-changing variants and strong gene-expression and splicing associations in African-inclusive cohorts, present in ancient African genomes back to about 7,800 years ago. Because the gene sits in a low-recombination region, long-term balancing selection is kept as a co-equal competing hypothesis alongside deep African structure or ghost-group introgression.
- **`chr18:77.97Mb` (*PARD6G*).** A chimeric stretch whose left and right halves pair differently with Denisova, with a strong expression association.
- **`chr22:32.29Mb`.** A highly diverse control stretch that matches both Denisova and all three Neanderthals.

Carriers of different stretches do not cluster in the same people, and all six core stretches are restricted to African and African-admixed populations. All demographic interpretations are untested hypotheses.

## Contents
- `paper/paper5.pdf` — compiled manuscript, 16 pages, US Letter, with four embedded figures and four tables.
- `paper/paper5.md` — manuscript source in Markdown.
- `paper/paper5.tex` — complete LaTeX counterpart of the manuscript, generated from `paper5.md` by `md_to_tex.py`.
- `paper/build_pdf.py` — builds `paper5.pdf` from `paper5.md` (Markdown to HTML to headless Chrome). It reads figures from `paper/figures/`, so copy the repository `figures/` directory to `paper/figures/` before rebuilding. Requires the Python `markdown` package and Google Chrome or Chromium.
- `paper/md_to_tex.py` — regenerates `paper/paper5.tex` from `paper/paper5.md`.
- `paper/make_figures.py` — regenerates all four figures from `results/wave2_step2_results.json` and `results/paper5_checks_results.json` and writes them to `figures/`. Requires `numpy` and `matplotlib`.
- `figures/` — four figures, each as a PNG and a vector PDF:
  - `fig1_longread_scoreboard` — unified long-read phylogeny and archaic-pairing scoreboard.
  - `fig2_chr1_denisova_sv` — the `chr1:197.78Mb` structural variant in modern and archaic genomes, and pairwise distance directionality.
  - `fig3_vrk3_pard6g_plateaus` — divergence plateaus, functional annotations, and local recombination context for *VRK3* and *PARD6G*.
  - `fig4_carrier_populations_and_overlap` — resolved carrier populations and pairwise co-occurrence across the six core stretches.
- `tables/` — four supplementary tables, each as TSV and Markdown:
  - `table1_master_scoreboard` — unified long-read scoreboard for all loci.
  - `table2_chr1_ancient_bam_reads` — raw-read archaic BAM genotyping at the `chr1:197.78Mb` insertion breakpoint.
  - `table3_functional_annotations` — functional, QTL, regulatory, and ancient-DNA annotations.
  - `table4_populations_overlaps_recomb` — carrier populations, pairwise co-occurrence, and recombination context.
- `sensitivity/overlap_sensitivity.json` — carrier co-occurrence sensitivity checks on the full 219-haplotype panel, the de-duplicated 215-haplotype panel, and African plus Puerto Rican (`PUR`) panels.
- `results/` — figure input data: `wave2_step2_results.json` (functional and selection annotations) and `paper5_checks_results.json` (archaic raw-read and structural-variant checks).

## Reproducing
Run `python3 paper/make_figures.py` from the repository root to regenerate the figures. To rebuild the PDF, copy `figures/` into `paper/figures/` and run `python3 paper/build_pdf.py`; run `python3 paper/md_to_tex.py` to regenerate the LaTeX file.

Primary data are public: HPRC Year 1 and HGSVC3 long-read assemblies, the 1000 Genomes Project (NYGC), NCBI HapMap Phase 3, Max Planck high-coverage archaic genomes, the Allen Ancient DNA Resource (AADR v66.p1), Ensembl VEP, ENCODE cCREs, the HapMap II recombination map, and Open Targets Genetics / eQTL Catalogue QTL catalogs.

## Related work
- Paper 1: Taylor, R. (2026). *Deeply Diverged African Haplotypes Challenge Models of Ancestral Structure and Ghost Admixture* (v4.3). Zenodo. https://doi.org/10.5281/zenodo.25414502. GitHub: https://github.com/FloridaHurricane/denisovan-west-african-ghost-dna
- Paper 2: Taylor, R. (2026). *Archaic Demography and Pan-African Structure Shape Deeply Diverged African Haplotypes*. Zenodo. https://doi.org/10.5281/zenodo.25437678. GitHub: https://github.com/FloridaHurricane/pan-african-deep-haplotypes
- Paper 3: Taylor, R. (2026). *Testing African Ghost-Population Introgression Against Weakly Structured Stems and Deep Mergers*. Zenodo. https://doi.org/10.5281/zenodo.25440377. GitHub: https://github.com/FloridaHurricane/african-ghost-introgression-tests
- Paper 4: Taylor, R. (2026). *Intra-Haplotype Diversity, Sub-Structure, and Ancient Sub-Saharan African Persistence of Deeply Diverged Pan-African Haplotypes*. Zenodo. https://doi.org/10.5281/zenodo.25443955. GitHub: https://github.com/FloridaHurricane/african-deep-haplotypes-ancient-dna

## License
Code is released under the MIT License. The manuscript, figures, and result tables are licensed under Creative Commons Attribution 4.0 International (CC BY 4.0). See `LICENSE`.
