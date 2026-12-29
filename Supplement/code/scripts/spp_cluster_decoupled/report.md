# Number of clusters: trades per cluster and trades per candidate

Thresholds of the base testbed: percentile rank 31 / 67, Spearman, matched on trade count -0.20 / 0.22.

| Mode | K | share of trade-count variance between clusters | eff. clusters | SD of excess (set SD) | SD of Spearman | false "carry-over" percentile rank | false "carry-over" Spearman | "carry-over" at α = 0,4 percentile rank | "carry-over" with α = 0,4 Spearman |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cluster | 2 | 0.80 | 1.0 | 0.20 | 0.159 | 2/100 | 7/100 | 2/30 | 3/30 |
| cluster | 5 | 0.96 | 1.2 | 0.34 | 0.207 | 10/100 | 18/100 | 9/30 | 15/30 |
| cluster | 10 | 0.97 | 1.5 | 0.52 | 0.210 | 16/100 | 15/100 | 19/30 | 27/30 |
| cluster | 25 | 0.98 | 3.2 | 0.40 | 0.156 | 8/100 | 6/100 | 24/30 | 30/30 |
| cluster | 50 | 0.98 | 6.2 | 0.31 | 0.151 | 7/100 | 10/100 | 29/30 | 30/30 |
| cluster | 125 | 0.98 | 15.0 | 0.28 | 0.132 | 6/100 | 6/100 | 30/30 | 30/30 |
| cluster | 500 | 0.98 | 57.5 | 0.24 | 0.116 | 4/100 | 2/100 | 30/30 | 30/30 |
| candidate | 2 | 0.00 | 1.1 | 0.63 | 0.470 | 35/100 | 38/100 | 17/30 | 17/30 |
| candidate | 5 | 0.00 | 1.5 | 0.66 | 0.367 | 22/100 | 31/100 | 23/30 | 27/30 |
| candidate | 10 | 0.00 | 2.5 | 0.53 | 0.239 | 17/100 | 22/100 | 27/30 | 29/30 |
| candidate | 25 | 0.01 | 5.6 | 0.39 | 0.198 | 10/100 | 13/100 | 30/30 | 30/30 |
| candidate | 50 | 0.02 | 10.7 | 0.30 | 0.161 | 3/100 | 9/100 | 30/30 | 30/30 |
| candidate | 125 | 0.05 | 25.7 | 0.25 | 0.138 | 4/100 | 6/100 | 30/30 | 30/30 |
| candidate | 500 | 0.20 | 87.0 | 0.23 | 0.116 | 2/100 | 4/100 | 30/30 | 30/30 |
