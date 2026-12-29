# Robustness to what is built into the generator

Null worlds 100 per type, configurations 30 worlds; matching on the IS trade count. "carry-over" by the thresholds of the base testbed: spp_place 30.89 / 67.41; ic_m -0.20 / 0.22; ic -0.26 / 0.24.

## "Carry-over" from 30 (configurations 1–5) and false "carry-over" on null worlds from 100: thresholds of the base testbed

| Variant | Statistic | Config. 1 | Config. 2 | Config. 3 | Config. 4 | Config. 5 | Null M | Null S |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| base | spp_place | 30 | 30 | 0 | 4 | 1 | 7 | 2 |
| base | ic_m | 30 | 30 | 0 | 3 | 0 | 10 | 1 |
| base | ic | 30 | 29 | 0 | 7 | 1 | 6 | 4 |
| base | sign "+" | 30 | 15 | 10 | 14 | 30 | — | — |
| channel 0,5 | spp_place | 30 | 20 | 0 | 3 | 0 | 7 | 0 |
| channel 0,5 | ic_m | 30 | 29 | 0 | 2 | 0 | 7 | 0 |
| channel 0,5 | ic | 30 | 18 | 0 | 1 | 0 | 10 | 0 |
| channel 0,5 | sign "+" | 30 | 6 | 0 | 15 | 30 | — | — |
| channel 1,0 | spp_place | 30 | 0 | 0 | 2 | 0 | 6 | 0 |
| channel 1,0 | ic_m | 30 | 3 | 0 | 2 | 0 | 7 | 0 |
| channel 1,0 | ic | 30 | 0 | 0 | 1 | 0 | 10 | 0 |
| channel 1,0 | sign "+" | 30 | 4 | 0 | 14 | 29 | — | — |
| trades ±30% | spp_place | 30 | 29 | 0 | 2 | 0 | 6 | 0 |
| trades ±30% | ic_m | 30 | 30 | 0 | 1 | 0 | 9 | 0 |
| trades ±30% | ic | 30 | 28 | 0 | 1 | 0 | 8 | 1 |
| trades ±30% | sign "+" | 30 | 14 | 10 | 19 | 30 | — | — |
| channel 1,0 + trades ±30% | spp_place | 29 | 0 | 0 | 2 | 0 | 9 | 0 |
| channel 1,0 + trades ±30% | ic_m | 30 | 1 | 0 | 2 | 0 | 8 | 0 |
| channel 1,0 + trades ±30% | ic | 30 | 0 | 0 | 2 | 0 | 7 | 0 |
| channel 1,0 + trades ±30% | sign "+" | 30 | 3 | 0 | 10 | 30 | — | — |
| trades not tied to the cluster | spp_place | 30 | 30 | 0 | 1 | 2 | 10 | 3 |
| trades not tied to the cluster | ic_m | 30 | 30 | 0 | 4 | 0 | 9 | 3 |
| trades not tied to the cluster | ic | 30 | 30 | 0 | 4 | 0 | 8 | 0 |
| trades not tied to the cluster | sign "+" | 30 | 10 | 6 | 14 | 30 | — | — |

## "Carry-over" from 30 (configurations 1–5) and false "carry-over" on null worlds from 100: thresholds of the variant's null worlds

| Variant | Statistic | Config. 1 | Config. 2 | Config. 3 | Config. 4 | Config. 5 | Null M | Null S |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| base | spp_place | 30 | 30 | 0 | 4 | 1 | 8 | 2 |
| base | ic_m | 30 | 30 | 0 | 3 | 0 | 9 | 1 |
| base | ic | 30 | 29 | 0 | 7 | 1 | 6 | 4 |
| base | sign "+" | 30 | 15 | 10 | 14 | 30 | — | — |
| channel 0,5 | spp_place | 30 | 22 | 0 | 4 | 0 | 10 | 0 |
| channel 0,5 | ic_m | 30 | 29 | 0 | 2 | 0 | 10 | 0 |
| channel 0,5 | ic | 30 | 20 | 0 | 1 | 0 | 10 | 0 |
| channel 0,5 | sign "+" | 30 | 6 | 0 | 15 | 30 | — | — |
| channel 1,0 | spp_place | 30 | 1 | 0 | 4 | 0 | 10 | 0 |
| channel 1,0 | ic_m | 30 | 5 | 0 | 2 | 0 | 10 | 0 |
| channel 1,0 | ic | 30 | 0 | 0 | 1 | 0 | 10 | 0 |
| channel 1,0 | sign "+" | 30 | 4 | 0 | 14 | 29 | — | — |
| trades ±30% | spp_place | 30 | 29 | 0 | 4 | 0 | 10 | 0 |
| trades ±30% | ic_m | 30 | 30 | 0 | 1 | 0 | 10 | 0 |
| trades ±30% | ic | 30 | 28 | 0 | 2 | 0 | 9 | 1 |
| trades ±30% | sign "+" | 30 | 14 | 10 | 19 | 30 | — | — |
| channel 1,0 + trades ±30% | spp_place | 30 | 1 | 0 | 3 | 0 | 10 | 0 |
| channel 1,0 + trades ±30% | ic_m | 30 | 3 | 0 | 4 | 0 | 10 | 0 |
| channel 1,0 + trades ±30% | ic | 30 | 1 | 0 | 2 | 0 | 10 | 0 |
| channel 1,0 + trades ±30% | sign "+" | 30 | 3 | 0 | 10 | 30 | — | — |
| trades not tied to the cluster | spp_place | 30 | 30 | 0 | 1 | 2 | 7 | 3 |
| trades not tied to the cluster | ic_m | 30 | 30 | 0 | 4 | 0 | 7 | 3 |
| trades not tied to the cluster | ic | 30 | 30 | 0 | 4 | 0 | 10 | 0 |
| trades not tied to the cluster | sign "+" | 30 | 10 | 6 | 14 | 30 | — | — |

