# Slicing x reading

Fixed chain: 30 histories per size, seeds 31000–31029. Random designs: 60 per size, seeds 32000–32059. Null chains: 60 per size, seeds 33000–33059. 2,500 candidates, generator of spp_catalog_six. The S = 6 chain is the article's chain; S = 12 repeats it twice. Truth of a split: latent link rho of train sum and test sum; alive above 0.25, inversion below -0.25.

AUC: probability that a randomly taken alive split has a higher value of the statistic than a randomly taken split that is not alive (0.5 is a coin). The separation is not compared across slicings: the two cuts test different problems (see the rho tables).

## S = 6 pieces

### Truth of the splits (fixed chain)

| Slicing | Splits per history | Distinct rho values | Alive splits: rho min / median / max | Splits with rho in (0.1, 0.25] | Alive / none / inversion |
|---|---:|---:|---|---:|---|
| combinatorial | 20 | 7 | 0.35 / 0.36 / 0.36 | 0.20 | 6 / 12 / 2 |
| walk-forward | 5 | 4 | 0.74 / 0.78 / 0.82 | 0.00 | 2 / 2 / 1 |

### Fixed chain: readings on the same splits

**Combinatorial** (600 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.543 | 0.531–0.560 | nan | +0.25 |
| champion: place, plain | 0.821 | 0.787–0.861 | nan | +0.58 |
| champion: place, equal frequency | 0.798 | 0.750–0.845 | nan | +0.53 |
| top 10%: place, plain | 0.922 | 0.892–0.950 | nan | +0.71 |
| top 10%: place, equal frequency | 0.940 | 0.918–0.965 | nan | +0.76 |
| top 10%: gap, equal frequency | 0.915 | 0.889–0.941 | nan | +0.74 |
| whole table: Spearman | 0.968 | 0.954–0.981 | nan | +0.78 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.100 (+0.056 to +0.149)
- equal frequency: +0.142 (+0.092 to +0.191)

**Walk-forward** (150 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.539 | 0.480–0.606 | 0.539 | +0.37 |
| champion: place, plain | 0.868 | 0.794–0.928 | 0.868 | +0.75 |
| champion: place, equal frequency | 0.921 | 0.874–0.968 | 0.921 | +0.75 |
| top 10%: place, plain | 0.954 | 0.922–0.980 | 0.954 | +0.86 |
| top 10%: place, equal frequency | 1.000 | 0.999–1.000 | 1.000 | +0.85 |
| top 10%: gap, equal frequency | 1.000 | 1.000–1.000 | 1.000 | +0.86 |
| whole table: Spearman | 0.978 | 0.960–0.992 | 0.978 | +0.89 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.087 (+0.035 to +0.139)
- equal frequency: +0.078 (+0.038 to +0.126)

### Fixed chain: operating points at a 5% null false-alarm rate

Each statistic gets the threshold that 5% of null splits (no ordering anywhere, random levels) reach, per slicing. The cells are the share of splits at or above it, by the true link rho of the split: alive (rho > 0.25), weak (0.1 < rho <= 0.25), none (|rho| <= 0.1), inverted (rho < -0.1). Classes with no splits show a dash.

**Combinatorial**

| Statistic | Threshold | Alive | Weak | None | Inverted |
|---|---:|---:|---:|---:|---:|
| champion: sign of the sum > 0 | > 0 | 1.00 | 0.97 | 0.91 | 0.80 |
| champion: place, plain | 98 | 0.41 | 0.12 | 0.09 | 0.00 |
| champion: place, equal frequency | 95 | 0.25 | 0.08 | 0.08 | 0.00 |
| top 10%: place, plain | 86 | 0.57 | 0.08 | 0.02 | 0.00 |
| top 10%: place, equal frequency | 64 | 0.97 | 0.53 | 0.23 | 0.00 |
| top 10%: gap, equal frequency | 11.09 | 0.99 | 0.76 | 0.41 | 0.00 |
| whole table: Spearman | 0.73 | 0.09 | 0.00 | 0.00 | 0.00 |

**Walk-forward**

| Statistic | Threshold | Alive | Weak | None | Inverted |
|---|---:|---:|---:|---:|---:|
| champion: sign of the sum > 0 | > 0 | 0.70 | – | 0.75 | 0.37 |
| champion: place, plain | 98 | 0.38 | – | 0.05 | 0.00 |
| champion: place, equal frequency | 97 | 0.30 | – | 0.02 | 0.00 |
| top 10%: place, plain | 85 | 0.70 | – | 0.02 | 0.00 |
| top 10%: place, equal frequency | 65 | 1.00 | – | 0.12 | 0.00 |
| top 10%: gap, equal frequency | 6.43 | 1.00 | – | 0.13 | 0.00 |
| whole table: Spearman | 0.76 | 0.48 | – | 0.00 | 0.00 |

### Random chain designs: readings on the same splits

**Combinatorial** (1200 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.630 | 0.591–0.666 | 0.597 | +0.24 |
| champion: place, plain | 0.882 | 0.841–0.923 | 0.848 | +0.74 |
| champion: place, equal frequency | 0.879 | 0.841–0.913 | 0.836 | +0.73 |
| top 10%: place, plain | 0.937 | 0.907–0.961 | 0.876 | +0.81 |
| top 10%: place, equal frequency | 0.971 | 0.953–0.986 | 0.912 | +0.88 |
| top 10%: gap, equal frequency | 0.979 | 0.965–0.991 | 0.939 | +0.92 |
| whole table: Spearman | 0.905 | 0.857–0.944 | 0.861 | +0.78 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.054 (+0.030 to +0.085)
- equal frequency: +0.092 (+0.065 to +0.123)

**Walk-forward** (300 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.616 | 0.563–0.671 | 0.629 | +0.24 |
| champion: place, plain | 0.880 | 0.836–0.924 | 0.861 | +0.75 |
| champion: place, equal frequency | 0.900 | 0.865–0.933 | 0.849 | +0.76 |
| top 10%: place, plain | 0.919 | 0.881–0.956 | 0.895 | +0.82 |
| top 10%: place, equal frequency | 0.978 | 0.957–0.992 | 0.941 | +0.90 |
| top 10%: gap, equal frequency | 0.985 | 0.971–0.994 | 0.974 | +0.93 |
| whole table: Spearman | 0.903 | 0.856–0.939 | 0.890 | +0.80 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.039 (+0.017 to +0.061)
- equal frequency: +0.078 (+0.051 to +0.110)

### Averages over splits (fixed chain)

| Statistic | Combinatorial mean | SD over histories | Walk-forward mean | SD over histories |
|---|---:|---:|---:|---:|
| share of splits: champion place < 50 (PBO-style) | 0.208 | 0.110 | 0.307 | 0.112 |
| share of splits: top-10% place (equal frequency) < 50 | 0.248 | 0.115 | 0.427 | 0.124 |
| share of splits: champion sum <= 0 | 0.060 | 0.057 | 0.347 | 0.154 |
| mean Spearman of the whole table | 0.279 | 0.095 | 0.196 | 0.046 |
| share of splits that are truly alive | 0.300 | 0.000 | 0.400 | 0.000 |

PBO-style share under combinatorial splitting, 20 splits: SD over histories 0.1123; SD if the splits were independent, allowing for different probabilities per split, 0.0737; design effect 2.3, so about 9 independent splits (95% interval 5–14, from the spread over 30 histories).

### Walk-forward step by step (fixed chain, mean over histories)

| Test piece | Truth | Test level (mean of all) | Champion sum > 0 | Champion place, plain | Champion place, equal frequency | Top-10% place, plain | Top-10% place, equal frequency | Top-10% gap, equal frequency |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | alive | +110.1 | 1.00 | 95 | 84 | 93 | 86 | +53.6 |
| 3 | alive | -65.0 | 0.40 | 83 | 90 | 81 | 87 | +55.5 |
| 4 | inversion | +53.2 | 0.37 | 11 | 9 | 13 | 11 | -53.1 |
| 5 | none | -0.3 | 0.50 | 55 | 53 | 52 | 52 | +0.5 |
| 6 | none | +111.2 | 1.00 | 74 | 45 | 69 | 46 | -1.3 |

### Stitched walk-forward path (fixed chain; sum over the test pieces, mean over histories)

| Average candidate | Champion at each step | Top-10% mean at each step | Oracle (best candidate in each test piece) |
|---:|---:|---:|---:|
| +209 | +336 | +296 | +742 |

Share of the distance from the average candidate to the oracle covered by the champion path: 0.235; by the top-10% path: 0.163.

## S = 12 pieces

### Truth of the splits (fixed chain)

| Slicing | Splits per history | Distinct rho values | Alive splits: rho min / median / max | Splits with rho in (0.1, 0.25] | Alive / none / inversion |
|---|---:|---:|---|---:|---|
| combinatorial | 924 | 36 | 0.27 / 0.46 / 0.53 | 0.11 | 682 / 208 / 34 |
| walk-forward | 11 | 8 | 0.70 / 0.72 / 0.82 | 0.00 | 5 / 4 / 2 |

### Fixed chain: readings on the same splits

**Combinatorial** (27720 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.520 | 0.512–0.528 | 0.508 | +0.05 |
| champion: place, plain | 0.808 | 0.771–0.838 | 0.674 | +0.45 |
| champion: place, equal frequency | 0.811 | 0.775–0.847 | 0.665 | +0.45 |
| top 10%: place, plain | 0.899 | 0.871–0.928 | 0.757 | +0.61 |
| top 10%: place, equal frequency | 0.959 | 0.943–0.975 | 0.783 | +0.68 |
| top 10%: gap, equal frequency | 0.918 | 0.899–0.936 | 0.763 | +0.63 |
| whole table: Spearman | 0.952 | 0.942–0.963 | 0.820 | +0.71 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.091 (+0.059 to +0.131)
- equal frequency: +0.148 (+0.115 to +0.184)

**Walk-forward** (330 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.555 | 0.507–0.599 | 0.555 | +0.29 |
| champion: place, plain | 0.869 | 0.824–0.910 | 0.869 | +0.70 |
| champion: place, equal frequency | 0.917 | 0.884–0.943 | 0.917 | +0.72 |
| top 10%: place, plain | 0.943 | 0.915–0.965 | 0.943 | +0.81 |
| top 10%: place, equal frequency | 1.000 | 0.999–1.000 | 1.000 | +0.85 |
| top 10%: gap, equal frequency | 1.000 | 1.000–1.000 | 1.000 | +0.86 |
| whole table: Spearman | 0.958 | 0.940–0.975 | 0.958 | +0.84 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.075 (+0.043 to +0.109)
- equal frequency: +0.083 (+0.054 to +0.119)

### Fixed chain: operating points at a 5% null false-alarm rate

Each statistic gets the threshold that 5% of null splits (no ordering anywhere, random levels) reach, per slicing. The cells are the share of splits at or above it, by the true link rho of the split: alive (rho > 0.25), weak (0.1 < rho <= 0.25), none (|rho| <= 0.1), inverted (rho < -0.1). Classes with no splits show a dash.

**Combinatorial**

| Statistic | Threshold | Alive | Weak | None | Inverted |
|---|---:|---:|---:|---:|---:|
| champion: sign of the sum > 0 | > 0 | 1.00 | 0.98 | 0.98 | 0.87 |
| champion: place, plain | 99 | 0.35 | 0.12 | 0.09 | 0.00 |
| champion: place, equal frequency | 96 | 0.28 | 0.10 | 0.07 | 0.00 |
| top 10%: place, plain | 88 | 0.69 | 0.16 | 0.09 | 0.00 |
| top 10%: place, equal frequency | 65 | 0.98 | 0.47 | 0.24 | 0.00 |
| top 10%: gap, equal frequency | 17.83 | 1.00 | 0.73 | 0.45 | 0.00 |
| whole table: Spearman | 0.74 | 0.47 | 0.00 | 0.00 | 0.00 |

**Walk-forward**

| Statistic | Threshold | Alive | Weak | None | Inverted |
|---|---:|---:|---:|---:|---:|
| champion: sign of the sum > 0 | > 0 | 0.76 | – | 0.76 | 0.43 |
| champion: place, plain | 99 | 0.35 | – | 0.05 | 0.00 |
| champion: place, equal frequency | 97 | 0.29 | – | 0.03 | 0.00 |
| top 10%: place, plain | 87 | 0.69 | – | 0.03 | 0.00 |
| top 10%: place, equal frequency | 64 | 1.00 | – | 0.15 | 0.00 |
| top 10%: gap, equal frequency | 6.47 | 1.00 | – | 0.17 | 0.00 |
| whole table: Spearman | 0.76 | 0.59 | – | 0.00 | 0.00 |

### Random chain designs: readings on the same splits

**Combinatorial** (55440 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.608 | 0.557–0.656 | 0.575 | +0.05 |
| champion: place, plain | 0.901 | 0.869–0.928 | 0.832 | +0.66 |
| champion: place, equal frequency | 0.901 | 0.879–0.919 | 0.800 | +0.61 |
| top 10%: place, plain | 0.937 | 0.906–0.963 | 0.871 | +0.72 |
| top 10%: place, equal frequency | 0.977 | 0.966–0.985 | 0.839 | +0.67 |
| top 10%: gap, equal frequency | 0.974 | 0.962–0.984 | 0.902 | +0.81 |
| whole table: Spearman | 0.921 | 0.885–0.954 | 0.889 | +0.76 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.036 (+0.022 to +0.054)
- equal frequency: +0.076 (+0.057 to +0.098)

**Walk-forward** (660 splits)

| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |
|---|---:|---|---:|---:|
| champion: sign of the sum > 0 | 0.661 | 0.626–0.696 | 0.653 | +0.29 |
| champion: place, plain | 0.891 | 0.868–0.915 | 0.858 | +0.75 |
| champion: place, equal frequency | 0.902 | 0.879–0.923 | 0.853 | +0.75 |
| top 10%: place, plain | 0.939 | 0.918–0.954 | 0.905 | +0.83 |
| top 10%: place, equal frequency | 0.982 | 0.969–0.990 | 0.937 | +0.88 |
| top 10%: gap, equal frequency | 0.986 | 0.979–0.992 | 0.969 | +0.92 |
| whole table: Spearman | 0.924 | 0.901–0.946 | 0.889 | +0.81 |

Paired difference, slice minus champion, same splits (95% interval over histories):

- plain: +0.047 (+0.031 to +0.066)
- equal frequency: +0.080 (+0.060 to +0.102)

### Averages over splits (fixed chain)

| Statistic | Combinatorial mean | SD over histories | Walk-forward mean | SD over histories |
|---|---:|---:|---:|---:|
| share of splits: champion place < 50 (PBO-style) | 0.071 | 0.041 | 0.282 | 0.092 |
| share of splits: top-10% place (equal frequency) < 50 | 0.087 | 0.029 | 0.367 | 0.080 |
| share of splits: champion sum <= 0 | 0.011 | 0.013 | 0.300 | 0.085 |
| mean Spearman of the whole table | 0.577 | 0.072 | 0.266 | 0.037 |
| share of splits that are truly alive | 0.738 | 0.000 | 0.455 | 0.000 |

PBO-style share under combinatorial splitting, 924 splits: SD over histories 0.0419; SD if the splits were independent, allowing for different probabilities per split, 0.0067; design effect 38.6, so about 24 independent splits (95% interval 13–38, from the spread over 30 histories).

### Walk-forward step by step (fixed chain, mean over histories)

| Test piece | Truth | Test level (mean of all) | Champion sum > 0 | Champion place, plain | Champion place, equal frequency | Top-10% place, plain | Top-10% place, equal frequency | Top-10% gap, equal frequency |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | alive | +110.1 | 1.00 | 95 | 84 | 93 | 86 | +53.6 |
| 3 | alive | -65.0 | 0.40 | 83 | 90 | 81 | 87 | +55.5 |
| 4 | inversion | +53.2 | 0.37 | 11 | 9 | 13 | 11 | -53.1 |
| 5 | none | -0.3 | 0.50 | 55 | 53 | 52 | 52 | +0.5 |
| 6 | none | +111.2 | 1.00 | 74 | 45 | 69 | 46 | -1.3 |
| 7 | alive | +129.7 | 1.00 | 96 | 86 | 92 | 84 | +58.2 |
| 8 | alive | +109.1 | 1.00 | 97 | 92 | 93 | 86 | +54.3 |
| 9 | alive | -64.0 | 0.40 | 80 | 88 | 77 | 86 | +51.6 |
| 10 | inversion | +51.4 | 0.50 | 17 | 11 | 20 | 12 | -52.5 |
| 11 | none | -1.2 | 0.53 | 50 | 49 | 48 | 48 | -0.6 |
| 12 | none | +112.5 | 1.00 | 84 | 59 | 76 | 53 | +1.7 |

### Stitched walk-forward path (fixed chain; sum over the test pieces, mean over histories)

| Average candidate | Champion at each step | Top-10% mean at each step | Oracle (best candidate in each test piece) |
|---:|---:|---:|---:|
| +547 | +943 | +815 | +1769 |

Share of the distance from the average candidate to the oracle covered by the champion path: 0.322; by the top-10% path: 0.219.

