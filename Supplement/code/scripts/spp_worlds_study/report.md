# Frequencies on fresh seeds

Configurations: 30 worlds per configuration, seeds 1000–1029 (configuration 5 shifted by 5000). Null worlds: 200 per type, seeds 2000–2199. Sensitivity curve: 30 worlds per cell, seeds 3000–3029.
The excess is exact: the mean of the selected share minus the mean of the whole family (plain measure), or minus the expectation of a random set with the same composition over trade-count deciles (matched on trade count). The percentile rank is the median of the members' ranks (matched: the rank among candidates with a similar trade count). The main share is the top 10%. The main reading is the rule "sum", matched on trade count.

## 1. Null worlds: what happens when there is no carry-over

A null world has an OOS ordering coefficient of 0. Two types: M (strong IS, middle OOS) and S (middle IS, strong OOS), each with 200 worlds each.

Check of the exact excess against 300 random sets (rule "sum", 10%, plain measure): maximum |difference| 0.36, median 0.05; SD of the random mean over draws 1.51 against the analytic 1.51.

### Share 1%

| Measure | Type | excess: mean | excess: SD across worlds | percentile rank: 5% / 50% / 95% | SD of z (plain measure) | share |z|≥5 |
|---|---|---:|---:|---|---:|---:|
| "sum", plain measure | M | -0.7 | 13.9 | 9 / 46 / 88 | 3.7 | 0.16 |
| "sum", plain measure | S | 12.1 | 17.8 | 29 / 67 / 91 | 2.8 | 0.17 |
| "sum", plain measure | both | 5.7 | 17.2 | 15 / 58 / 90 | 3.5 | 0.17 |
| "sum", matched on trade count | M | -0.1 | 12.7 | 14 / 50 / 84 | — | — |
| "sum", matched on trade count | S | 0.9 | 10.0 | 19 / 51 / 84 | — | — |
| "sum", matched on trade count | both | 0.4 | 11.4 | 17 / 50 / 84 | — | — |
| "average trade", average-trade measure | M | 0.0005 | 0.0343 | 7 / 50 / 90 | 3.9 | 0.21 |
| "average trade", average-trade measure | S | 0.0001 | 0.0246 | 14 / 49 / 87 | 2.9 | 0.07 |
| "average trade", average-trade measure | both | 0.0003 | 0.0298 | 11 / 49 / 89 | 3.5 | 0.14 |
| "average trade", matched on trade count | M | 0.6 | 11.7 | 15 / 50 / 88 | — | — |
| "average trade", matched on trade count | S | -0.4 | 9.1 | 16 / 49 / 81 | — | — |
| "average trade", matched on trade count | both | 0.1 | 10.5 | 15 / 49 / 85 | — | — |

### Share 5%

| Measure | Type | excess: mean | excess: SD across worlds | percentile rank: 5% / 50% / 95% | SD of z (plain measure) | share |z|≥5 |
|---|---|---:|---:|---|---:|---:|
| "sum", plain measure | M | -0.1 | 9.8 | 16 / 50 / 78 | 5.9 | 0.41 |
| "sum", plain measure | S | 7.7 | 11.7 | 35 / 60 / 80 | 4.2 | 0.31 |
| "sum", plain measure | both | 3.8 | 11.5 | 23 / 56 / 80 | 5.3 | 0.36 |
| "sum", matched on trade count | M | 0.2 | 8.6 | 23 / 51 / 76 | — | — |
| "sum", matched on trade count | S | 0.7 | 6.0 | 30 / 51 / 71 | — | — |
| "sum", matched on trade count | both | 0.4 | 7.4 | 28 / 51 / 74 | — | — |
| "average trade", average-trade measure | M | -0.0013 | 0.0220 | 19 / 51 / 80 | 5.8 | 0.40 |
| "average trade", average-trade measure | S | 0.0003 | 0.0144 | 25 / 51 / 72 | 3.9 | 0.23 |
| "average trade", average-trade measure | both | -0.0005 | 0.0186 | 22 / 51 / 76 | 4.9 | 0.31 |
| "average trade", matched on trade count | M | -0.1 | 7.9 | 22 / 49 / 77 | — | — |
| "average trade", matched on trade count | S | -0.0 | 5.6 | 28 / 51 / 69 | — | — |
| "average trade", matched on trade count | both | -0.0 | 6.8 | 26 / 50 / 74 | — | — |

### Share 10%

| Measure | Type | excess: mean | excess: SD across worlds | percentile rank: 5% / 50% / 95% | SD of z (plain measure) | share |z|≥5 |
|---|---|---:|---:|---|---:|---:|
| "sum", plain measure | M | -0.4 | 7.5 | 26 / 49 / 73 | 6.6 | 0.42 |
| "sum", plain measure | S | 5.5 | 8.7 | 38 / 56 / 74 | 4.5 | 0.36 |
| "sum", plain measure | both | 2.5 | 8.7 | 30 / 54 / 74 | 5.9 | 0.39 |
| "sum", matched on trade count | M | -0.2 | 6.3 | 30 / 51 / 69 | — | — |
| "sum", matched on trade count | S | 0.3 | 4.3 | 35 / 51 / 65 | — | — |
| "sum", matched on trade count | both | 0.1 | 5.4 | 31 / 51 / 67 | — | — |
| "average trade", average-trade measure | M | -0.0011 | 0.0166 | 25 / 50 / 75 | 6.4 | 0.41 |
| "average trade", average-trade measure | S | 0.0000 | 0.0103 | 33 / 51 / 65 | 4.0 | 0.23 |
| "average trade", average-trade measure | both | -0.0005 | 0.0138 | 28 / 50 / 69 | 5.3 | 0.32 |
| "average trade", matched on trade count | M | -0.2 | 6.3 | 28 / 51 / 72 | — | — |
| "average trade", matched on trade count | S | -0.0 | 4.0 | 34 / 50 / 63 | — | — |
| "average trade", matched on trade count | both | -0.1 | 5.3 | 30 / 50 / 68 | — | — |

### Share 30%

| Measure | Type | excess: mean | excess: SD across worlds | percentile rank: 5% / 50% / 95% | SD of z (plain measure) | share |z|≥5 |
|---|---|---:|---:|---|---:|---:|
| "sum", plain measure | M | -0.1 | 4.4 | 34 / 50 / 66 | 7.4 | 0.49 |
| "sum", plain measure | S | 1.5 | 5.1 | 40 / 51 / 63 | 5.3 | 0.35 |
| "sum", plain measure | both | 0.7 | 4.8 | 37 / 51 / 64 | 6.5 | 0.42 |
| "sum", matched on trade count | M | -0.0 | 3.6 | 37 / 50 / 62 | — | — |
| "sum", matched on trade count | S | 0.0 | 2.3 | 40 / 50 / 58 | — | — |
| "sum", matched on trade count | both | -0.0 | 3.0 | 40 / 50 / 60 | — | — |
| "average trade", average-trade measure | M | -0.0004 | 0.0096 | 35 / 50 / 64 | 7.1 | 0.51 |
| "average trade", average-trade measure | S | -0.0001 | 0.0058 | 41 / 51 / 59 | 4.5 | 0.26 |
| "average trade", average-trade measure | both | -0.0002 | 0.0079 | 37 / 50 / 63 | 6.0 | 0.38 |
| "average trade", matched on trade count | M | -0.1 | 3.6 | 37 / 50 / 63 | — | — |
| "average trade", matched on trade count | S | -0.0 | 2.3 | 40 / 50 / 58 | — | — |
| "average trade", matched on trade count | both | -0.1 | 3.1 | 39 / 50 / 61 | — | — |

Percentile-rank thresholds (5% and 95% of the null distribution, both types together), top 10%:

| Measure | lower threshold | upper threshold |
|---|---:|---:|
| "sum", plain measure | 30 | 74 |
| "sum", matched on trade count | 31 | 67 |
| "average trade", average-trade measure | 28 | 69 |
| "average trade", matched on trade count | 30 | 68 |

Verdict by the percentile rank of the top 10%: "carry-over": the rank is not below the upper threshold; "inversion": not above the lower one; otherwise "no verdict". Thresholds are fixed on null worlds 2000+ and applied to other seeds.

Frequency of false verdicts on null worlds (the same worlds that set the thresholds; should be ≈5% per tail) by type:

| Measure | Type | false "carry-over" | false "inversion" |
|---|---|---:|---:|
| "sum", plain measure | M | 0.045 | 0.095 |
| "sum", plain measure | S | 0.060 | 0.005 |
| "sum", matched on trade count | M | 0.085 | 0.085 |
| "sum", matched on trade count | S | 0.015 | 0.015 |
| "average trade", average-trade measure | M | 0.080 | 0.085 |
| "average trade", average-trade measure | S | 0.020 | 0.015 |
| "average trade", matched on trade count | M | 0.090 | 0.090 |
| "average trade", matched on trade count | S | 0.010 | 0.010 |

## 2. Configurations: sign of the sum against the verdict by percentile rank

Scalar "keep": the selected candidate's OOS sum is above zero. Top-5 "keep": the mean sum of the five best is above zero. SPP verdict "keep": the percentile rank of the top 10% is above the upper null threshold. Correct decision: keep if the ordering is alive on OOS (configurations 1 and 2), stop otherwise (3, 4, 5).

### 1. Strong after strong, ordering preserved

Family on OOS: mean sum +111.1, share in the black 0.99. Rank link of average trade +0.82, of the sum +0.85, of trade count and sum +0.41.

| Measure | Scalar: champion | Scalar: top-5 | SPP: carry-over | SPP: no verdict | SPP: inversion | Correct decisions: scalar / top-5 / SPP | False calm: scalar / SPP | False alarm: scalar / SPP | Champion percentile rank | Group percentile rank 10% | Excess 10%: mean |
|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| "sum", plain measure | 30/30 | 30/30 | 30/30 | 0/30 | 0/30 | 30 / 30 / 30 | 0 / 0 | 0 / 0 | 98 | 93 | +77.0 |
| "sum", matched on trade count | 30/30 | 30/30 | 30/30 | 0/30 | 0/30 | 30 / 30 / 30 | 0 / 0 | 0 / 0 | 94 | 85 | +53.0 |
| "average trade", average-trade measure | 30/30 | 30/30 | 30/30 | 0/30 | 0/30 | 30 / 30 / 30 | 0 / 0 | 0 / 0 | 96 | 92 | +0.1385 |
| "average trade", matched on trade count | 30/30 | 30/30 | 29/30 | 1/30 | 0/30 | 30 / 30 / 29 | 0 / 0 | 0 / 1 | 89 | 87 | +50.0 |

Main reading ("sum", matched on trade count): sign of the champion × verdict by the percentile rank of the top 10%.

| | carry-over | no verdict | inversion |
|---|---:|---:|---:|
| sign "+" | 30 | 0 | 0 |
| sign "−" | 0 | 0 | 0 |

### 2. Weak after strong, ordering preserved

Family on OOS: mean sum -63.5, share in the black 0.08. Rank link of average trade +0.81, of the sum +0.46, of trade count and sum -0.43.

| Measure | Scalar: champion | Scalar: top-5 | SPP: carry-over | SPP: no verdict | SPP: inversion | Correct decisions: scalar / top-5 / SPP | False calm: scalar / SPP | False alarm: scalar / SPP | Champion percentile rank | Group percentile rank 10% | Excess 10%: mean |
|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| "sum", plain measure | 15/30 | 14/30 | 21/30 | 9/30 | 0/30 | 15 / 14 / 21 | 0 / 0 | 15 / 9 | 85 | 78 | +38.4 |
| "sum", matched on trade count | 15/30 | 14/30 | 30/30 | 0/30 | 0/30 | 15 / 14 / 30 | 0 / 0 | 15 / 0 | 93 | 85 | +50.4 |
| "average trade", average-trade measure | 21/30 | 23/30 | 30/30 | 0/30 | 0/30 | 21 / 23 / 30 | 0 / 0 | 9 / 0 | 94 | 92 | +0.1386 |
| "average trade", matched on trade count | 21/30 | 23/30 | 30/30 | 0/30 | 0/30 | 21 / 23 / 30 | 0 / 0 | 9 / 0 | 86 | 88 | +50.4 |

Main reading ("sum", matched on trade count): sign of the champion × verdict by the percentile rank of the top 10%.

| | carry-over | no verdict | inversion |
|---|---:|---:|---:|
| sign "+" | 15 | 0 | 0 |
| sign "−" | 15 | 0 | 0 |

### 3. Inversion (weak → strong, ordering flipped)

Family on OOS: mean sum +55.5, share in the black 0.89. Rank link of average trade -0.79, of the sum -0.81, of trade count and sum +0.41.

| Measure | Scalar: champion | Scalar: top-5 | SPP: carry-over | SPP: no verdict | SPP: inversion | Correct decisions: scalar / top-5 / SPP | False calm: scalar / SPP | False alarm: scalar / SPP | Champion percentile rank | Group percentile rank 10% | Excess 10%: mean |
|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| "sum", plain measure | 10/30 | 11/30 | 0/30 | 0/30 | 30/30 | 20 / 19 / 30 | 10 / 0 | 0 / 0 | 8 | 9 | -56.2 |
| "sum", matched on trade count | 10/30 | 11/30 | 0/30 | 0/30 | 30/30 | 20 / 19 / 30 | 10 / 0 | 0 / 0 | 13 | 12 | -46.6 |
| "average trade", average-trade measure | 8/30 | 8/30 | 0/30 | 0/30 | 30/30 | 22 / 22 / 30 | 8 / 0 | 0 / 0 | 6 | 8 | -0.1231 |
| "average trade", matched on trade count | 8/30 | 8/30 | 0/30 | 0/30 | 30/30 | 22 / 22 / 30 | 8 / 0 | 0 / 0 | 11 | 13 | -43.8 |

Main reading ("sum", matched on trade count): sign of the champion × verdict by the percentile rank of the top 10%.

| | carry-over | no verdict | inversion |
|---|---:|---:|---:|
| sign "+" | 0 | 0 | 10 |
| sign "−" | 0 | 0 | 20 |

### 4. Random carry-over, middle OOS

Family on OOS: mean sum +1.6, share in the black 0.52. Rank link of average trade +0.01, of the sum +0.01, of trade count and sum +0.02.

| Measure | Scalar: champion | Scalar: top-5 | SPP: carry-over | SPP: no verdict | SPP: inversion | Correct decisions: scalar / top-5 / SPP | False calm: scalar / SPP | False alarm: scalar / SPP | Champion percentile rank | Group percentile rank 10% | Excess 10%: mean |
|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| "sum", plain measure | 14/30 | 16/30 | 2/30 | 25/30 | 3/30 | 16 / 14 / 28 | 14 / 2 | 0 / 0 | 49 | 50 | -0.1 |
| "sum", matched on trade count | 14/30 | 16/30 | 4/30 | 23/30 | 3/30 | 16 / 14 / 26 | 14 / 4 | 0 / 0 | 48 | 48 | -0.4 |
| "average trade", average-trade measure | 19/30 | 18/30 | 6/30 | 21/30 | 3/30 | 11 / 12 / 24 | 19 / 6 | 0 / 0 | 55 | 51 | +0.0025 |
| "average trade", matched on trade count | 19/30 | 18/30 | 5/30 | 23/30 | 2/30 | 11 / 12 / 25 | 19 / 5 | 0 / 0 | 55 | 51 | +1.1 |

Main reading ("sum", matched on trade count): sign of the champion × verdict by the percentile rank of the top 10%.

| | carry-over | no verdict | inversion |
|---|---:|---:|---:|
| sign "+" | 4 | 9 | 1 |
| sign "−" | 0 | 14 | 2 |

### 5. Random carry-over, strong OOS

Family on OOS: mean sum +110.1, share in the black 1.00. Rank link of average trade +0.01, of the sum -0.01, of trade count and sum +0.82.

| Measure | Scalar: champion | Scalar: top-5 | SPP: carry-over | SPP: no verdict | SPP: inversion | Correct decisions: scalar / top-5 / SPP | False calm: scalar / SPP | False alarm: scalar / SPP | Champion percentile rank | Group percentile rank 10% | Excess 10%: mean |
|---|---:|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| "sum", plain measure | 30/30 | 30/30 | 3/30 | 26/30 | 1/30 | 0 / 0 / 27 | 30 / 3 | 0 / 0 | 67 | 53 | +3.6 |
| "sum", matched on trade count | 30/30 | 30/30 | 1/30 | 28/30 | 1/30 | 0 / 0 / 29 | 30 / 1 | 0 / 0 | 55 | 50 | +0.4 |
| "average trade", average-trade measure | 30/30 | 30/30 | 2/30 | 27/30 | 1/30 | 0 / 0 / 28 | 30 / 2 | 0 / 0 | 39 | 50 | -0.0005 |
| "average trade", matched on trade count | 30/30 | 30/30 | 2/30 | 28/30 | 0/30 | 0 / 0 / 28 | 30 / 2 | 0 / 0 | 42 | 50 | +0.0 |

Main reading ("sum", matched on trade count): sign of the champion × verdict by the percentile rank of the top 10%.

| | carry-over | no verdict | inversion |
|---|---:|---:|---:|
| sign "+" | 1 | 28 | 1 |
| sign "−" | 0 | 0 | 0 |

## 3. Sensitivity: share of worlds with the verdict "carry-over" by the OOS ordering coefficient

IS: ordering coefficient 1,00, shift +0,05. Thresholds are from the null worlds, section 1. The mean rank link of average trade shows how the ordering coefficient translates into an observed link.

| OOS level | Ordering coefficient | Rank link of average trade | Champion by sum in the black | "sum", plain: carry-over | "sum", matched: carry-over | "average trade", average-trade measure: carry-over | "average trade", matched: carry-over |
|---|---:|---:|---:|---:|---:|---:|---:|
| strong | 0.0 | +0.04 | 23/30 | 4/30 | 3/30 | 1/30 | 1/30 |
| strong | 0.2 | +0.41 | 30/30 | 25/30 | 19/30 | 25/30 | 24/30 |
| strong | 0.4 | +0.64 | 30/30 | 30/30 | 30/30 | 30/30 | 29/30 |
| strong | 0.6 | +0.76 | 30/30 | 30/30 | 30/30 | 30/30 | 30/30 |
| strong | 0.8 | +0.82 | 30/30 | 30/30 | 30/30 | 30/30 | 30/30 |
| medium | 0.0 | +0.04 | 18/30 | 2/30 | 4/30 | 2/30 | 3/30 |
| medium | 0.2 | +0.40 | 30/30 | 23/30 | 21/30 | 23/30 | 22/30 |
| medium | 0.4 | +0.63 | 30/30 | 30/30 | 29/30 | 30/30 | 29/30 |
| medium | 0.6 | +0.76 | 30/30 | 30/30 | 30/30 | 30/30 | 30/30 |
| medium | 0.8 | +0.82 | 30/30 | 30/30 | 30/30 | 30/30 | 30/30 |

