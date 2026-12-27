# Table 4. Pairwise Carrier Co-Occurrence Across the Six Core Stretches (n=219 Long-Read Haplotypes, 108 Sample IDs; BH FDR & Bonferroni Adjusted)

| Stretch A | Stretch B | n_A / n_B (haps) | Shared Haps (Expected) | Fisher p (Haplotype) | BH FDR (Haplotype) | Bonferroni (Haplotype) | Shared Individuals | Fisher p (Individual) | BH FDR (Individual) | Bonferroni (Individual) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chr1:197.78Mb | chr10 Block D | 11 / 10 | 2 (0.50) | 0.0829 | 0.4905 | 1.0000 | 2 | 0.1953 | 0.3663 | 1.0000 |
| chr1:197.78Mb | chr18:77.97Mb (PARD6G) | 11 / 11 | 1 (0.55) | 0.4404 | 0.6340 | 1.0000 | 2 | 0.1953 | 0.3663 | 1.0000 |
| chr1:197.78Mb | chr19:50.49Mb (VRK3) | 11 / 23 | 2 (1.16) | 0.3245 | 0.6340 | 1.0000 | 3 | 0.3895 | 0.5312 | 1.0000 |
| chr1:197.78Mb | chr5:99.49Mb | 11 / 26 | 0 (1.31) | 0.3689 | 0.6340 | 1.0000 | 2 | 1.0000 | 1.0000 | 1.0000 |
| chr1:197.78Mb | chr22:32.29Mb | 11 / 13 | 2 (0.65) | 0.1321 | 0.4905 | 1.0000 | 3 | 0.0809 | 0.2362 | 1.0000 |
| chr10 Block D | chr18:77.97Mb (PARD6G) | 10 / 11 | 1 (0.50) | 0.4094 | 0.6340 | 1.0000 | 1 | 0.5574 | 0.6968 | 1.0000 |
| chr10 Block D | chr19:50.49Mb (VRK3) | 10 / 23 | 1 (1.05) | 1.0000 | 1.0000 | 1.0000 | 2 | 0.6713 | 0.7746 | 1.0000 |
| chr10 Block D | chr5:99.49Mb | 10 / 26 | 2 (1.19) | 0.3373 | 0.6340 | 1.0000 | 4 | 0.0945 | 0.2362 | 1.0000 |
| chr10 Block D | chr22:32.29Mb | 10 / 13 | 1 (0.59) | 0.4649 | 0.6340 | 1.0000 | 2 | 0.2617 | 0.3926 | 1.0000 |
| chr18:77.97Mb (PARD6G) | chr19:50.49Mb (VRK3) | 11 / 23 | 1 (1.16) | 1.0000 | 1.0000 | 1.0000 | 1 | 1.0000 | 1.0000 | 1.0000 |
| chr18:77.97Mb (PARD6G) | chr5:99.49Mb | 11 / 26 | 2 (1.31) | 0.6242 | 0.7296 | 1.0000 | 4 | 0.0945 | 0.2362 | 1.0000 |
| chr18:77.97Mb (PARD6G) | chr22:32.29Mb | 11 / 13 | 2 (0.65) | 0.1321 | 0.4905 | 1.0000 | 2 | 0.2617 | 0.3926 | 1.0000 |
| chr19:50.49Mb (VRK3) | chr5:99.49Mb | 23 / 26 | 5 (2.73) | 0.1635 | 0.4905 | 1.0000 | 8 | 0.0341 | 0.2201 | 0.5120 |
| chr19:50.49Mb (VRK3) | chr22:32.29Mb | 23 / 13 | 2 (1.37) | 0.6323 | 0.7296 | 1.0000 | 5 | 0.0440 | 0.2201 | 0.6604 |
| chr5:99.49Mb | chr22:32.29Mb | 26 / 13 | 6 (1.54) | **1.53e-3** | **0.0229** | **0.0229** | 6 | 0.0191 | 0.2201 | 0.2865 |

Notes: Multiple-testing correction computed across all 15 pairwise comparisons (Benjamini-Hochberg FDR and Bonferroni), at both the haplotype (n = 219) and individual (n = 108 sample IDs) levels. Panel composition: the 219 haplotypes come from 108 sample IDs = 105 diploid individuals assembled by one consortium (210 haplotypes) + CHM13 (1 haploid HPRC assembly) + 2 diploid individuals assembled independently by both HPRC and HGSVC3 (HG00733, PUR; HG02818, GWD; 4 haplotypes each). Sensitivity checks: de-duplicating the two dual-consortium individuals (215 haplotypes) leaves all conclusions unchanged (chr5 vs chr22 p = 0.0017, BH FDR = 0.0254); restricting to AFR + African-admixed PUR haplotypes only (124 haplotypes, 60 individuals) leaves the chr5 vs chr22 overlap nominal (p = 0.0291) but not significant after correction (BH FDR = 0.437). Resolved sample populations (previously UNK in 1000G table): NA21309 = MKK (AFR, HapMap3), NA21487 = MKK (AFR, HapMap3/BioSamples), HG02559 = ACB (AFR, IGSR). Carrier populations after resolution: chr1:197.78Mb = 11 AFR (4 LWK, 3 ASW, 1 ACB, 1 ESN, 1 MSL, 1 MKK); chr10 Block D = 10 AFR (3 GWD, 2 YRI, 1 ACB, 1 ESN, 1 LWK, 1 MSL, 1 MKK); chr18:77.97Mb = 10 AFR + 1 African-admixed PUR (AMR); chr19:50.49Mb (VRK3) = 18 AFR + 5 African-admixed PUR (AMR); chr5:99.49Mb = 25 AFR + 1 African-admixed PUR (AMR); chr22:32.29Mb = 13 AFR. Zero carriers occur in EUR, EAS, SAS, or non-PUR AMR. Recombination rates (HapMap II GRCh37, genome-wide 30 kb percentile): VRK3 0.113 cM/Mb (21.3%), chr5 0.143 (25.4%), chr18 0.154 (26.7%), chr1 0.243 (36.1%), Block D 0.403 (47.5%), chr22 0.415 (48.2%).
