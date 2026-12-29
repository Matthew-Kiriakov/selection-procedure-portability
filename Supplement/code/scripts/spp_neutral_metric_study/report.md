# PBO indicator and rank logits under a frequency-neutral measure

Measures: `sum` (total of +1 / -1 outcomes), `avg` (sum / trades), `tstat` (sum / sqrt(trades)). The same measure is used in-sample and out-of-sample. Ties in the OOS measure use the average rank.

## A. Chains: the below-median indicator and the rank logits under three measures

30 chains of six pieces (seeds 4000-4029), the same as the ribbon study. Splits: one piece as test and five as training (6 per chain), and three versus three (all 20 combinations). The same measure is used in-sample (to choose the champion) and out-of-sample (to rank it). The indicator is omega < 0.5, i.e. the logit is below zero.

### A1. One piece on test (6 splits per chain)

| Test piece | Type | Indicator, sum | Indicator, avg | Indicator, tstat | Champion in the red, sum | Slice place, sum | Slice place, avg | Slice place, tstat |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | strong | 0/30 | 2/30 | 0/30 | 0/30 | 89 | 87 | 86 |
| 2 | strong | 0/30 | 0/30 | 1/30 | 0/30 | 89 | 89 | 88 |
| 3 | weak, order kept | 7/30 | 0/30 | 2/30 | 24/30 | 59 | 89 | 76 |
| 4 | strong, inverted | 29/30 | 30/30 | 30/30 | 22/30 | 14 | 7 | 9 |
| 5 | no order, medium | 17/30 | 10/30 | 11/30 | 15/30 | 48 | 53 | 50 |
| 6 | no order, strong | 6/30 | 18/30 | 12/30 | 0/30 | 72 | 53 | 55 |

Check against the ribbon study (raw sum, place < 50 by row-order ties): piece 1: 0 vs 0, piece 2: 0 vs 0, piece 3: 7 vs 7, piece 4: 29 vs 29, piece 5: 17 vs 17, piece 6: 6 vs 6. Differences come from tie handling only.

### A2. Three pieces on test (20 splits per chain)

| Measure | Indicator: mean over chains | SD across chains | Min | Max | Logit mean | Logit p10 / p50 / p90 | Champion in the red |
|---|---:|---:|---:|---:|---:|---|---:|
| sum | 0.26 | 0.14 | 0.00 | 0.55 | +1.52 | -1.55 / +1.49 / +4.54 | 0.07 |
| avg | 0.28 | 0.10 | 0.15 | 0.45 | +1.08 | -2.37 / +1.22 / +4.12 | 0.06 |
| tstat | 0.33 | 0.15 | 0.05 | 0.65 | +1.05 | -2.08 / +1.00 / +4.29 | 0.07 |

A3. One piece on test, pooled over pieces and chains (the same quantities):

| Measure | Indicator | Logit mean | Logit p10 / p50 / p90 |
|---|---:|---:|---|
| sum | 0.33 | +1.24 | -2.47 / +1.19 / +4.99 |
| avg | 0.33 | +0.76 | -4.05 / +1.10 / +4.11 |
| tstat | 0.31 | +0.98 | -3.20 / +1.17 / +4.48 |

## B. Controlled test: skill fixed, level and frequency spread varied

200 worlds per frequency spread (seeds 60000+). Training piece: ordering 1.0, shift +0.05. Test piece: ordering 0.8 (skill present) or 0.0 (no skill), level shift as listed. Frequency spread scales the candidates' deviation from the mean trade count (447): 0 = every candidate trades the same number of times, 1 = the testbed, 2 = twice the testbed spread. The cell is the share of worlds in which the champion chosen by the measure lands below the OOS median of that measure.

### B1. Test ordering 0.8 (skill present)

| Frequency spread | Shift | Set mean sum | Set in the black | Indicator, sum | Indicator, avg | Indicator, tstat |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | -1.15 | -113 | 0% | 0% | 0% | 0% |
| 0 | -0.85 | -58 | 9% | 0% | 0% | 0% |
| 0 | -0.45 | +17 | 65% | 0% | 0% | 0% |
| 0 | +0.05 | +106 | 100% | 0% | 0% | 0% |
| 0 | +0.55 | +191 | 100% | 0% | 0% | 0% |
| 1 | -1.15 | -118 | 1% | 13% | 0% | 1% |
| 1 | -0.85 | -61 | 10% | 6% | 0% | 0% |
| 1 | -0.45 | +14 | 61% | 0% | 0% | 0% |
| 1 | +0.05 | +108 | 100% | 0% | 0% | 0% |
| 1 | +0.55 | +194 | 100% | 0% | 0% | 0% |
| 2 | -1.15 | -123 | 2% | 62% | 0% | 10% |
| 2 | -0.85 | -67 | 12% | 27% | 1% | 2% |
| 2 | -0.45 | +10 | 61% | 3% | 2% | 0% |
| 2 | +0.05 | +107 | 99% | 0% | 0% | 0% |
| 2 | +0.55 | +195 | 100% | 0% | 2% | 0% |

### B2. Test ordering 0.0 (no skill; a neutral measure should give about 50%)

| Frequency spread | Shift | Set mean sum | Set in the black | Indicator, sum | Indicator, avg | Indicator, tstat |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | -1.15 | -199 | 0% | 54% | 54% | 54% |
| 0 | -0.85 | -150 | 0% | 46% | 46% | 46% |
| 0 | -0.45 | -83 | 0% | 50% | 50% | 50% |
| 0 | +0.05 | +9 | 67% | 52% | 52% | 52% |
| 0 | +0.55 | +100 | 100% | 52% | 52% | 52% |
| 1 | -1.15 | -205 | 0% | 96% | 46% | 70% |
| 1 | -0.85 | -156 | 0% | 94% | 50% | 68% |
| 1 | -0.45 | -85 | 0% | 85% | 48% | 62% |
| 1 | +0.05 | +10 | 66% | 44% | 52% | 48% |
| 1 | +0.55 | +103 | 100% | 10% | 48% | 33% |
| 2 | -1.15 | -210 | 0% | 100% | 45% | 92% |
| 2 | -0.85 | -160 | 0% | 100% | 48% | 86% |
| 2 | -0.45 | -87 | 0% | 99% | 48% | 80% |
| 2 | +0.05 | +9 | 67% | 41% | 46% | 50% |
| 2 | +0.55 | +104 | 100% | 2% | 48% | 19% |

### B3. Level sensitivity: range of the indicator across the five shifts

| Test ordering | Frequency spread | Range, sum | Range, avg | Range, tstat |
|---:|---:|---:|---:|---:|
| 0.8 | 0 | 0 pts | 0 pts | 0 pts |
| 0.8 | 1 | 13 pts | 0 pts | 1 pts |
| 0.8 | 2 | 62 pts | 2 pts | 10 pts |
| 0.0 | 0 | 7 pts | 7 pts | 7 pts |
| 0.0 | 1 | 86 pts | 7 pts | 37 pts |
| 0.0 | 2 | 98 pts | 3 pts | 73 pts |

With 200 worlds a share has a standard error of about 4 points at 50% and less near 0 or 100, so ranges under 15 points are within noise.

### B4. Top-10% slice place under the three measures (mean over worlds)

| Test ordering | Frequency spread | Shift | Slice place, sum | Slice place, avg | Slice place, tstat |
|---:|---:|---:|---:|---:|---:|
| 0.8 | 0 | -1.15 | 92 | 92 | 92 |
| 0.8 | 0 | -0.85 | 92 | 92 | 92 |
| 0.8 | 0 | -0.45 | 92 | 92 | 92 |
| 0.8 | 0 | +0.05 | 92 | 92 | 92 |
| 0.8 | 0 | +0.55 | 92 | 92 | 92 |
| 0.8 | 1 | -1.15 | 69 | 93 | 87 |
| 0.8 | 1 | -0.85 | 80 | 93 | 89 |
| 0.8 | 1 | -0.45 | 90 | 93 | 92 |
| 0.8 | 1 | +0.05 | 93 | 93 | 93 |
| 0.8 | 1 | +0.55 | 93 | 92 | 92 |
| 0.8 | 2 | -1.15 | 41 | 92 | 69 |
| 0.8 | 2 | -0.85 | 56 | 92 | 78 |
| 0.8 | 2 | -0.45 | 88 | 92 | 89 |
| 0.8 | 2 | +0.05 | 94 | 92 | 93 |
| 0.8 | 2 | +0.55 | 93 | 92 | 92 |
| 0.0 | 0 | -1.15 | 50 | 50 | 50 |
| 0.0 | 0 | -0.85 | 52 | 52 | 52 |
| 0.0 | 0 | -0.45 | 50 | 50 | 50 |
| 0.0 | 0 | +0.05 | 49 | 49 | 49 |
| 0.0 | 0 | +0.55 | 49 | 49 | 49 |
| 0.0 | 1 | -1.15 | 24 | 51 | 39 |
| 0.0 | 1 | -0.85 | 25 | 48 | 40 |
| 0.0 | 1 | -0.45 | 29 | 51 | 45 |
| 0.0 | 1 | +0.05 | 53 | 50 | 50 |
| 0.0 | 1 | +0.55 | 73 | 50 | 57 |
| 0.0 | 2 | -1.15 | 17 | 51 | 30 |
| 0.0 | 2 | -0.85 | 17 | 50 | 31 |
| 0.0 | 2 | -0.45 | 20 | 51 | 34 |
| 0.0 | 2 | +0.05 | 59 | 49 | 52 |
| 0.0 | 2 | +0.55 | 81 | 50 | 67 |
