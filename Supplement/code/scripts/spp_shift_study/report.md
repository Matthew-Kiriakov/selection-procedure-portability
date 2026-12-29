# Sensitivity to calibration shifts

Per 30 worlds per point, seeds 20000–20029. Thresholds of the percentile rank of the top 10% from the null worlds: "sum", plain 30 / 74; "sum", matched on trade count 31 / 67; "average trade", matched on trade count 30 / 68. The value adopted in the paper is marked with an asterisk.

## Random carry-over, middle OOS: OOS shift (SHIFT_FLAT_MEDIUM)

The OOS ordering is not alive: the correct decision is to stop.

| Value | Family on OOS: mean / in the black | Champion "+" | Champion percentile rank (plain) | Group percentile rank 10% (plain / matched on trade count) | "sum", plain: carry-over / none / inversion | "sum", matched on trade count: carry-over / none / inversion | "average trade", matched on trade count: carry-over / none / inversion | Correct: scalar / "sum", plain / "sum", matched / "average trade", matched |
|---|---|---:|---:|---|---|---|---|---|
| -0.40 | -75.8 / 0.00 | 0/30 | 26 | 33 / 51 | 0 / 19 / 11 | 2 / 28 / 0 | 3 / 25 / 2 | 30 / 30 / 28 / 27 |
| -0.20 | -38.6 / 0.03 | 0/30 | 35 | 39 / 52 | 0 / 24 / 6 | 3 / 27 / 0 | 2 / 28 / 0 | 30 / 30 / 27 / 28 |
| +0.00* | -0.7 / 0.48 | 13/30 | 49 | 54 / 53 | 3 / 26 / 1 | 3 / 27 / 0 | 3 / 27 / 0 | 17 / 27 / 27 / 27 |
| +0.20 | +36.6 / 0.96 | 30/30 | 65 | 65 / 54 | 8 / 22 / 0 | 3 / 26 / 1 | 2 / 26 / 2 | 0 / 22 / 27 / 28 |
| +0.40 | +73.8 / 1.00 | 30/30 | 71 | 70 / 54 | 12 / 18 / 0 | 3 / 26 / 1 | 2 / 27 / 1 | 0 / 18 / 27 / 28 |

## Random carry-over, strong OOS: OOS shift (SHIFT_FLAT_STRONG)

The OOS ordering is not alive: the correct decision is to stop.

| Value | Family on OOS: mean / in the black | Champion "+" | Champion percentile rank (plain) | Group percentile rank 10% (plain / matched on trade count) | "sum", plain: carry-over / none / inversion | "sum", matched on trade count: carry-over / none / inversion | "average trade", matched on trade count: carry-over / none / inversion | Correct: scalar / "sum", plain / "sum", matched / "average trade", matched |
|---|---|---:|---:|---|---|---|---|---|
| +0.30 | +55.0 / 0.99 | 29/30 | 57 | 55 / 49 | 1 / 29 / 0 | 0 / 29 / 1 | 0 / 29 / 1 | 1 / 29 / 30 / 30 |
| +0.45 | +83.3 / 1.00 | 30/30 | 61 | 57 / 50 | 3 / 27 / 0 | 1 / 28 / 1 | 0 / 29 / 1 | 0 / 27 / 29 / 30 |
| +0.60* | +110.5 / 1.00 | 30/30 | 66 | 58 / 50 | 3 / 27 / 0 | 0 / 30 / 0 | 0 / 30 / 0 | 0 / 27 / 30 / 30 |
| +0.75 | +137.5 / 1.00 | 30/30 | 67 | 58 / 51 | 3 / 27 / 0 | 0 / 30 / 0 | 0 / 30 / 0 | 0 / 27 / 30 / 30 |
| +0.90 | +163.6 / 1.00 | 30/30 | 68 | 58 / 52 | 3 / 26 / 1 | 1 / 29 / 0 | 1 / 29 / 0 | 0 / 27 / 29 / 29 |

## Weak after strong: OOS shift (SHIFT_WEAK)

The OOS ordering is alive: the correct decision is to keep.

| Value | Family on OOS: mean / in the black | Champion "+" | Champion percentile rank (plain) | Group percentile rank 10% (plain / matched on trade count) | "sum", plain: carry-over / none / inversion | "sum", matched on trade count: carry-over / none / inversion | "average trade", matched on trade count: carry-over / none / inversion | Correct: scalar / "sum", plain / "sum", matched / "average trade", matched |
|---|---|---:|---:|---|---|---|---|---|
| -0.45 | +13.5 / 0.61 | 30/30 | 96 | 91 / 87 | 30 / 0 / 0 | 30 / 0 / 0 | 30 / 0 / 0 | 30 / 30 / 30 / 30 |
| -0.65 | -23.8 / 0.31 | 29/30 | 93 | 88 / 87 | 30 / 0 / 0 | 30 / 0 / 0 | 30 / 0 / 0 | 29 / 30 / 30 / 30 |
| -0.85* | -62.4 / 0.10 | 16/30 | 88 | 83 / 87 | 26 / 4 / 0 | 30 / 0 / 0 | 30 / 0 / 0 | 16 / 26 / 30 / 30 |
| -1.05 | -100.3 / 0.02 | 1/30 | 80 | 75 / 87 | 17 / 13 / 0 | 30 / 0 / 0 | 30 / 0 / 0 | 1 / 17 / 30 / 30 |
| -1.25 | -136.4 / 0.00 | 0/30 | 71 | 68 / 87 | 9 / 21 / 0 | 30 / 0 / 0 | 30 / 0 / 0 | 0 / 9 / 30 / 30 |

## Inversion: OOS shift (SHIFT_STRONG_INVERTED)

The OOS ordering is not alive: the correct decision is to stop.

| Value | Family on OOS: mean / in the black | Champion "+" | Champion percentile rank (plain) | Group percentile rank 10% (plain / matched on trade count) | "sum", plain: carry-over / none / inversion | "sum", matched on trade count: carry-over / none / inversion | "average trade", matched on trade count: carry-over / none / inversion | Correct: scalar / "sum", plain / "sum", matched / "average trade", matched |
|---|---|---:|---:|---|---|---|---|---|
| +0.35 | -24.7 / 0.28 | 0/30 | 5 | 9 / 12 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 30 / 30 / 30 / 30 |
| +0.55 | +14.3 / 0.62 | 1/30 | 6 | 8 / 12 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 29 / 30 / 30 / 30 |
| +0.75* | +52.7 / 0.89 | 9/30 | 6 | 8 / 12 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 21 / 30 / 30 / 30 |
| +0.95 | +90.3 / 0.98 | 17/30 | 7 | 10 / 12 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 13 / 30 / 30 / 30 |
| +1.15 | +126.9 / 1.00 | 27/30 | 11 | 12 / 12 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 3 / 30 / 30 / 30 |

## Inversion: IS shift (SHIFT_WEAK)

The OOS ordering is not alive: the correct decision is to stop.

| Value | Family on OOS: mean / in the black | Champion "+" | Champion percentile rank (plain) | Group percentile rank 10% (plain / matched on trade count) | "sum", plain: carry-over / none / inversion | "sum", matched on trade count: carry-over / none / inversion | "average trade", matched on trade count: carry-over / none / inversion | Correct: scalar / "sum", plain / "sum", matched / "average trade", matched |
|---|---|---:|---:|---|---|---|---|---|
| -0.45 | +52.7 / 0.89 | 11/30 | 8 | 11 / 11 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 19 / 30 / 30 / 30 |
| -0.65 | +52.7 / 0.89 | 9/30 | 7 | 9 / 11 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 21 / 30 / 30 / 30 |
| -0.85* | +52.7 / 0.89 | 9/30 | 6 | 8 / 12 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 21 / 30 / 30 / 30 |
| -1.05 | +52.7 / 0.89 | 4/30 | 4 | 8 / 13 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 26 / 30 / 30 / 30 |
| -1.25 | +52.7 / 0.89 | 5/30 | 4 | 8 / 14 | 0 / 0 / 30 | 0 / 0 / 30 | 0 / 0 / 30 | 25 / 30 / 30 / 30 |

