# Thirty chains of six segments

Chains: 30, seeds 4000–4029. Thresholds of the percentile rank of the top 10% matched on trade count trades from the null worlds: rule "sum" 31 / 67, rule "average trade" 30 / 68.

## 1. Rolling steps (IS is the previous segment)

Scalar "keep": the champion's OOS sum > 0. SPP "keep": verdict "carry-over". Correct decision: keep if the OOS ordering is alive.

| Step | OOS | Ordering coeff. | Ordering alive | Champion "+" | Champion percentile rank | Group percentile rank 10% (matched on trade count) | Excess 10% (matched on trade count) | Carry-over / no verdict / inversion (rule "sum") | Correct: scalar / SPP "sum" / SPP "average trade" |
|---|---|---:|---|---:|---:|---:|---:|---|---|
| 1→2 | strong | +0.82 | yes | 30/30 | 96 | 87 | +57.3 | 30 / 0 / 0 | 30 / 30 / 30 |
| 2→3 | weak | +0.78 | yes | 12/30 | 85 | 85 | +51.2 | 30 / 0 / 0 | 12 / 30 / 30 |
| 3→4 | strong (inversion) | -0.72 | no | 3/30 | 5 | 13 | -46.3 | 0 / 1 / 29 | 27 / 30 / 30 |
| 4→5 | middle | +0.00 | no | 14/30 | 47 | 50 | +0.9 | 3 / 25 / 2 | 16 / 27 / 28 |
| 5→6 | strong | +0.00 | no | 30/30 | 56 | 48 | -0.6 | 0 / 30 / 0 | 0 / 30 / 29 |

### Count of "pluses out of five" per chain

Number of chains with k positive steps out of five: k=0: 0, k=1: 0, k=2: 8, k=3: 16, k=4: 5, k=5: 1.
Mean number of pluses per chain 2.97. Chains with four or more pluses: 6/30.
Of 89 positive steps, on steps without a live ordering: 47 (53%).
Pluses without a live ordering per chain: mean 1.57, minimum 1, maximum 3. Chains where with ≥4 pluses two or more pluses lack an ordering: 6/30.
Steps with the verdict "carry-over" per chain (rule "sum"): mean 2.10; there are two live steps in a chain.

## 2. Combinatorial slicings

The "below the middle" bit: the selected candidate's OOS percentile rank < 50. "In the red": the selected's sum ≤ 0. Top share: the top 10% by IS sum; its excess and percentile rank are matched on trade count: "excess < 0» and "percentile rank < 50».

### One segment on OOS (6 splits per chain)

| OOS segment | Segment type | Below the middle | In the red | Top-share excess < 0 (matched on trade count) | Top-share percentile rank < 50 | Selected percentile rank (plain) | Top-share percentile rank (matched on trade count) | Top-share excess (matched on trade count) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | strong | 0/30 | 0/30 | 0/30 | 0/30 | 93 | 80 | +50.8 |
| 2 | strong | 0/30 | 0/30 | 0/30 | 0/30 | 90 | 80 | +44.7 |
| 3 | weak | 7/30 | 24/30 | 0/30 | 0/30 | 69 | 77 | +37.3 |
| 4 | strong, inversion | 29/30 | 22/30 | 30/30 | 30/30 | 12 | 12 | -53.3 |
| 5 | middle | 17/30 | 15/30 | 18/30 | 17/30 | 45 | 50 | +0.2 |
| 6 | strong | 6/30 | 0/30 | 13/30 | 15/30 | 72 | 50 | +0.5 |

Share of splits below the middle per chain: mean 0.33, SD across chains 0.17, from 0.00 to 0.67. In the red: mean 0.34. Group excess < 0: mean 0.34.

### Three segments on OOS (20 splits per chain)

| Indicator | Mean over chains | SD across chains | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Below the middle (the bit, as in PBO) | 0.26 | 0.14 | 0.00 | 0.55 |
| In the red (probability of loss) | 0.07 | 0.05 | 0.00 | 0.20 |
| Group excess < 0 | 0.24 | 0.14 | 0.10 | 0.50 |
| Group percentile rank < 50 | 0.26 | 0.14 | 0.10 | 0.50 |

### Agreement between the "below the middle" bit and the group excess (all splits of all chains)

| Splits | Bit and excess<0 | Bit, excess≥0 | No bit, excess<0 | No bit, excess≥0 | Total |
|---|---:|---:|---:|---:|---:|
| One segment | 44 | 15 | 17 | 104 | 180 |
| Three segments | 100 | 54 | 46 | 400 | 600 |

Disagreements: "bit, excess≥0" means the champion is below the middle and the group above a random set; "no bit, excess<0" means the champion is above the middle and the group worse than a random set.

