# Number of clusters at a fixed 2 500 candidates

Null worlds: 100 per K, seeds 9000–9099. OOS ordering (coefficient 0.4): 30 per K, seeds 9500–9529. Threshold of the percentile rank of the top 10% matched on trade count from the null worlds of K = 50 of section 4.1: 31 / 67.

## Null worlds

| K | candidates per cluster | clusters in the top 10% | eff. clusters | SD of excess (set SD) | percentile rank 5% / 50% / 95% | false "carry-over" / "inversion" at the threshold of K = 50 |
|---:|---:|---:|---:|---:|---|---|
| 2 | 1250 | 1.2 | 1.0 | 0.20 | 33 / 49 / 61 | 0.02 / 0.05 |
| 5 | 500 | 1.6 | 1.2 | 0.34 | 24 / 50 / 70 | 0.10 / 0.08 |
| 10 | 250 | 2.5 | 1.5 | 0.52 | 23 / 48 / 76 | 0.16 / 0.18 |
| 25 | 100 | 5.5 | 3.2 | 0.40 | 25 / 47 / 72 | 0.08 / 0.16 |
| 50 | 50 | 9.3 | 6.2 | 0.31 | 31 / 51 / 69 | 0.07 / 0.05 |
| 125 | 20 | 21.0 | 15.0 | 0.28 | 32 / 50 / 68 | 0.06 / 0.03 |
| 500 | 5 | 68.1 | 57.5 | 0.24 | 37 / 49 / 65 | 0.04 / 0.02 |

## OOS ordering (coefficient 0.4)

| K | rank link of average trade: by candidates | by cluster means | "carry-over" at the threshold of K = 50 | sign of the champion "+" |
|---:|---:|---:|---:|---:|
| 2 | +0.14 | — | 2/30 | 30/30 |
| 5 | +0.48 | +0.54 | 9/30 | 30/30 |
| 10 | +0.60 | +0.66 | 19/30 | 30/30 |
| 25 | +0.65 | +0.69 | 24/30 | 30/30 |
| 50 | +0.66 | +0.72 | 29/30 | 30/30 |
| 125 | +0.65 | +0.70 | 30/30 | 30/30 |
| 500 | +0.64 | +0.69 | 30/30 | 30/30 |

