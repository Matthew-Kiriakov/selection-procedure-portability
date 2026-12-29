# Selection Procedure Portability: three readings of one out-of-sample step

**Matvey Kiriakov** · Version 3 · ORCID 0009-0004-2523-5524 · [Zenodo v3](https://doi.org/10.5281/zenodo.25721526)

Version 3 supersedes the historical examples in versions 1 and 2. We exclude the third A1 pair because fixed settings changed. The previous B batch calculation could use future exits when allocating slots. We withdraw those B results and replace them with event-driven estimates. The new C examples are retrospective.

## Abstract

A profitable out-of-sample (OOS) winner can trail most candidates. Conversely, an unsuccessful winner may belong to a group that did well. Selection Procedure Portability describes a walk-forward step at three scales. It records the winner's percentile, the median percentile of a group frozen in training, and the rank correlation across the candidate set. A simulation varies period level and ordering. On fixed chains the winner's profit sign discriminates positive latent links from other splits with an area under the ROC curve of 0.52–0.56. In pooled random designs the top decile improves on the winner's percentile by 0.04–0.05 in area. Matching by trade count helps when frequency transmits level, but misses ordering under heterogeneous exposure. Thirty-seven retrospective windows from three implementations illustrate how the readings separate. In one window the winner reaches percentile 98.9 while its group's median is 29.4. In another the corresponding values are 1.8 and 79.3. These examples illustrate interpretation. They supply no decision threshold or estimate of future profitability.

**Keywords:** backtest overfitting; walk-forward; strategy selection; out-of-sample; trade frequency; combinatorial cross-validation

**Key messages**

- The sign of the selected candidate's OOS P&L mixes period level with selection.
- On the simulated chains the frozen slice discriminates better than the winner’s rank.
- A mean over mixed splits depends on the mix of splits, not only on the world.
- Shared pieces reduce the effective sample size for the simulated below-median share.

## 1. Introduction

A walk-forward step ranks candidates in sample (IS), freezes the choice, and reports the OOS result of the winner. The usual summary is its sign. On a strong test period almost every candidate is in the black, on a weak one almost none is. In both cases the ordering among candidates may have survived, vanished or flipped, and the sign cannot tell these apart. The labels non-robust, overfit and bad period do not close the question.

**The sign as an identity.** Let μ be the mean OOS result and e the selected candidate's deviation from it. Its result is μ + e. All candidates share the sign of μ if |μ| exceeds the largest absolute deviation. The ratio of the mean to the standard deviation alone does not determine the winner's sign. The simulation quantifies how frequently signed outcomes disagree with a known ordering.

**Relation to PBO.** The probability of backtest overfitting (PBO; Bailey, Borwein, López de Prado and Zhu 2017) evaluates a selection procedure by the OOS rank of the IS-best candidate over combinatorial splits, and keeps four analyses: PBO (the share of splits in which that candidate lands below the OOS median, one summary of the distribution of rank logits), performance degradation (the regression of its OOS result on its IS result), the probability of loss, and stochastic dominance (whether the selected candidates' OOS distribution beats that of all candidates). The authors point out that the probability of loss can be high while PBO is low, for reasons other than overfitting, and that PBO can be high when all candidates are skilful but alike. They also argue that the symmetric design of the splits means a decline can only come from overfitting and not from differences between training and testing sets. This paper starts from the first two observations and examines the last claim: on the testbed, differences between training and testing sets, here the period level, move the readings of the raw sum (Sections 4.6 and 4.7). PBO is usually computed on the Sharpe ratio, which does not depend on trade count in the same way, so this is a statement about the sum and not a refutation of PBO. The slice reading below is close in spirit to stochastic dominance and the rank IC to performance degradation. What differs is the object (a frozen group rather than one name), the level of the whole set reported beside the rank, and the explicit separation of the slicing from the reading.

**Portability is not overfitting.** In PBO, overfitting is defined by an outcome: the IS-best candidate lands below the OOS median. That is evidence that the selection did not carry over. It is not evidence that the IS result was fitted noise: a change of regime, or many skilful candidates that are alike, produce the same outcome. I use portability for the first and make no claim about the second.

**Contribution.** Four things are added, none of them a replacement for PBO.

1. A testbed with period level and ordering set in advance, so that the sign and the rank readings can be scored against a known truth (Sections 3 and 4).
2. A reading of the frozen top slice, and of the level of the whole set, beside the champion's percentile rank (Section 2).
3. A separation of the slicing from the reading: combinatorial and expanding walk-forward slicings crossed with the champion and slice readings (Section 4.6).
4. A check of how the rank readings depend on trade frequency, with a per-trade measure that removes the dependence on the testbed and a second level channel that defeats it (Sections 4.7 and 4.8).

Other procedures answer other questions. Multiple-testing corrections (White 2000; Romano and Wolf 2005; Hansen 2005; Harvey and Liu 2015) ask whether the best of many rules beats a benchmark by more than reuse of the same history explains. The deflated Sharpe ratio (Bailey and López de Prado 2014) compares the best Sharpe ratio with a threshold that grows with the number of trials. Neither looks at the next segment. Combinatorial purged cross-validation (López de Prado 2018) is not implemented here.

## 2. Three readings and two slicings

**Readings.** One step, three widths. They answer different questions and may disagree.

*Table 1. The three readings.*

| Reading | What is looked at | What a high value says | What it does not say |
|---|---|---|---|
| Champion | The one name ranked first IS: its OOS sum and percentile rank | This name did well on this window | That the procedure carries over; on few windows its percentile rank is too noisy |
| Top slice | The frozen group (here the top 10%): median percentile rank and excess | The group the rule froze sits above the set | That every name in it did, or that the ladder below is alive |
| Procedure | The whole set: decile ladder, rank correlation of the IS score with the OOS result | The ordering the rule used is still visible | A money result: a declining ladder can sit entirely in the red |

A candidate is a rule with a sum of trade outcomes on each segment. For a given score the training data determine membership. Historical score choices in Section 5 are retrospective.

**Sign.** The OOS sum of the selected candidate.

**Percentile rank.** Candidates are ordered by OOS sum from worst to best. The percentile rank of the candidate at position j (j = 1 is the worst, n is the set size) is 100(j − 1)/n, so the worst has 0 and the best just under 100. The percentile rank of a slice is the median of its members' percentile ranks. Ties are ordered by row number (average ranks in 4.7).

**Excess.** For a top slice of size k, the mean OOS sum of the slice minus the expected mean of a random sample of k candidates without replacement. The expectation is the set mean, computed exactly. The main slice is 10%.

**Matched excess and percentile rank.** A candidate's OOS sum depends on its number of trades: on a strong segment it grows with it, on a weak one it falls, if the period level reaches the sum through entry frequency. The matched excess compares the slice with a sample of the same size and the same composition across ten IS trade-count quantile bins; the matched percentile rank is the percentile rank among candidates of similar trade count. Both are exact, with no random draws; the comparison with a characteristic-matched benchmark follows Daniel, Grinblatt, Titman and Wermers (1997). They are a side row, not a replacement for the sum.

**Rank IC.** The Spearman coefficient (the information coefficient of Grinold and Kahn 2000) between the IS score and the OOS sum across the set.

**Slicings.** The chain is S consecutive pieces of one history. In *expanding walk-forward* the training set is pieces 1 to k and the test is piece k + 1. In the *combinatorial* scheme every way of putting S/2 pieces on the training side and the rest on the test side is taken, C(S, S/2) splits, and a training piece may lie after a test piece; this is the scheme used to estimate PBO. A combinatorial test side is a sum of several pieces. Either reading can be applied to either slicing.

## 3. Testbed

A candidate trades a subset of a stream of 4,000 opportunities and skips the rest. A taken opportunity yields +1 or −1, a skipped one 0, and a candidate's sum is the sum of its outcomes. There are no costs, no leverage and no reward-to-risk ratio, so that no convention about point value enters the ordering.

There are 2,500 candidates in 50 clusters of 50 similar candidates. A trade-count base is assigned to each cluster and each candidate adds noise to it; a candidate's trade count is the same on all segments (mean 447, SD 107). All candidates take subsets of one stream of opportunities, and the outcome of a taken opportunity is shared by everyone who took it.

The probability of a plus on a taken opportunity is a sigmoid of its latent quality. On a segment the latent quality is the ordering coefficient times the common opportunity quality, plus noise of width chosen to give unit variance, plus a shift. A positive coefficient preserves the advantage of candidates that took opportunities of high common quality, zero leaves noise, a negative one flips the ordering. The shift sets the level of the segment. At the same shift a higher coefficient also raises the set mean, so for each configuration the shift is chosen to separate level from ordering. Constants and seeds are in the supplement. Shifts were tuned on seeds 41, 100, 7 and 19; all frequencies in the paper use other seeds.

A replicate is one realization of the generator. Thresholds for "the ordering is visible" come from null replicates in which the OOS ordering is unrelated to the IS ordering: the matched top-10% percentile rank is at or above the upper or at or below the lower empirical cutoff (approximately 67.4115 and 30.8947), the 95th and 5th percentiles of 400 null replicates. On these nulls the sign of the selected is positive in 96 of 200 replicates of one type and 200 of 200 of the other, tracking the OOS level; on 400 held-out null replicates 22 cross the upper cutoff (5.5%) and 16 cross the lower (4.0%). Plain cutoffs round to 30 and 74. Calculations use the stored cutoffs before rounding. The thresholds belong to this generator and depend on how clustered the top slice is: at the thresholds tuned for 50 clusters the false alarms range from 2% to 16% across cluster counts from 2 to 500, and the conversion of a rank correlation into an ordering coefficient is not guaranteed at a few clusters (supplement).

## 4. Results on the testbed

### 4.1 Five configurations

Five IS→OOS pairs, 30 replicates each. The rule is the IS sum, freezing the top 10%. Percentile rank of the selected is plain; percentile rank and excess of the slice are matched.

*Table 2. Five configurations: the sign, the percentile rank of the selected candidate and the slice.*

| Configuration | OOS set: mean sum / in the black | Sign of selected "+" | Percentile rank of selected | Percentile rank of top 10% | Excess 10% |
|---|---:|---:|---:|---:|---:|
| Strong after strong, ordering preserved | +111.1 / 99% | 30/30 | 98 | 85 | +53.0 |
| Weak after strong, ordering preserved | −63.5 / 8% | 15/30 | 85 | 85 | +50.4 |
| Ordering inversion (weak → strong) | +55.5 / 89% | 10/30 | 8 | 12 | −46.6 |
| No ordering, middle OOS | +1.6 / 52% | 14/30 | 49 | 48 | −0.4 |
| No ordering, strong OOS | +110.1 / 100% | 30/30 | 67 | 50 | +0.4 |

On a strong period with preserved ordering the sign and the slice agree. On a weak period with preserved ordering 8% of candidates are in the black, the sign of the selected is a coin flip (15 of 30), and the slice sits at 85: the ordering is alive, the money is not. Under inversion the set is in the black and the sign is positive in 10 of 30 replicates, in which it would have kept a flipped selection; the slice sits at 12. With no ordering on a strong period everyone has a plus, the sign is positive in 30 of 30, and the slice sits at 50. The sign of the mean of the top five behaves like the sign of the single selected.

### 4.2 Dependence on level

The error rate of the sign depends on how strong or weak the test segment is, so it is shown as a function of level (seeds 20000–20029; the asterisk row repeats the setting of 4.1 on other seeds, hence −62 / 10% and 16 of 30 against −63.5 / 8% and 15 of 30). In the last two columns a replicate counts when the percentile rank of the top 10% is at or above the upper threshold.

*Table 3. Sign and slice as a function of the OOS level, weak after strong.*

| OOS shift, weak after strong | Set: mean sum / in the black | Sign of selected "+" | Slice above threshold, plain | Slice above threshold, matched |
|---|---|---:|---:|---:|
| −0.45 | +14 / 61% | 30/30 | 30/30 | 30/30 |
| −0.65 | −24 / 31% | 29/30 | 30/30 | 30/30 |
| −0.85* | −62 / 10% | 16/30 | 26/30 | 30/30 |
| −1.05 | −100 / 2% | 1/30 | 17/30 | 30/30 |
| −1.25 | −136 / 0% | 0/30 | 9/30 | 30/30 |

With the ordering preserved the sign falls from 30 of 30 to 0 of 30 as the segment weakens, while the matched slice stays visible throughout. Under inversion the sign is positive in 0 of 30 replicates at shift +0.35 and in 27 of 30 at +1.15, and the slice is below the lower threshold in all of them. With no ordering and a strong test segment (shift +0.40) the plain slice shows a false carry-over in 12 of 30 replicates, the matched one in 3 of 30, and the sign is positive in 30 of 30. The share of pluses is a point on this curve, not a frequency in the market.

![Figure 1. Share of replicates in which the reading matched the preset ordering, as a function of OOS period level.](figures/spp_level_curves.png)

*Figure 1. Share of replicates in which the reading matched the preset ordering, as a function of OOS period level.*

### 4.3 The ladder at a weak period

The ladder is the mean OOS sum across ten slices of the set ordered by the IS score. Mean over 30 replicates.

*Table 4. Mean OOS sum of ten slices of the set, ordered by the IS score.*

| Configuration | Set | Slice 1 (IS top) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 (bottom) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Weak after strong, ordering preserved | −63 | −25 | −42 | −49 | −53 | −58 | −64 | −70 | −75 | −90 | −109 |
| Ordering inversion | +56 | −1 | +18 | +30 | +39 | +48 | +57 | +69 | +80 | +93 | +122 |
| No ordering, strong OOS | +110 | +114 | +110 | +109 | +109 | +109 | +108 | +108 | +109 | +111 | +114 |

On the weak period the ladder declines and the top slice stays in the red (29% of its candidates in the black). Under inversion it rises toward the bottom of the IS ranking. Without ordering it is flat. Ranking by average trade instead of sum changes the group's frequency: on the weak period the top 10% by sum have 558 trades against 463 for the set and return −25.0, while the top 10% by average trade have 419 trades and return +1.2, at almost identical matched percentile ranks (85 and 88).

### 4.4 Weak ordering

At an OOS ordering coefficient of 0.2 (rank IC of average trade +0.41) the matched slice shows the ordering in 19 of 30 replicates at shift +0.05 and 21 of 30 at 0.00; at 0.4 in 30 and 29 of 30; at zero in 3 and 4 of 30 as false alarms. The sign is positive in 30 of 30 at 0.2, since 93% and 87% of candidates are already in the black. These frequencies depend on the generator. A historical correlation cannot identify its latent coefficient.

### 4.5 Chains of six segments

A chain is six segments of one history: strong, strong, weak, strong with inverted ordering, middle, strong. The rolling rule trains on the previous segment; 30 chains (seeds 4000–4029).

*Table 5. Chains of six segments.*

| Step | OOS segment | Ordering coefficient | Sign of selected "+" | Percentile rank of selected | Percentile rank of top 10% | Excess 10% |
|---|---|---:|---:|---:|---:|---:|
| 1→2 | strong | +0.82 | 30/30 | 96 | 87 | +57.3 |
| 2→3 | weak | +0.78 | 12/30 | 85 | 85 | +51.2 |
| 3→4 | strong, inversion | −0.72 | 3/30 | 5 | 13 | −46.3 |
| 4→5 | middle | 0.00 | 14/30 | 47 | 50 | +0.9 |
| 5→6 | strong | 0.00 | 30/30 | 56 | 48 | −0.6 |

A chain has on average 2.97 pluses out of five steps. Of 89 positive steps, 47 (53%) lie where the ordering is absent or inverted. This share is set by the composition of the chain (three steps of five without a live ordering) and does not estimate how often it happens. At step 5→6 the sign is positive in 30 of 30 chains and the slice is at 48.

### 4.6 Slicing and reading

The same chains are cut both ways and read both ways. Part one uses the chain of 4.5 for S = 6 and repeats it twice for S = 12, with 30 new histories per size (seeds 31000–31029). Part two draws 60 random chain designs per size, each piece with a random ordering coefficient and level, to check that the result does not belong to one chain (seeds 32000–32059).

*Truth.* For a split the generator gives the latent link ρ between the training sum and the test sum:

ρ = A_tr·A_te / √((A_tr² + V_tr)(A_te² + V_te)),

where A is the sum of ordering coefficients on the side and V the sum of (1 − coefficient²). A split is alive if ρ > 0.25 and inverted if ρ < −0.25; the cut is a convention. A statistic is scored by the AUC of separating alive splits from the rest (0.5 is a coin, 1 is perfect). The two slicings test different problems and the separation is **not compared across slicings**. At S = 6 the alive combinatorial splits have ρ of 0.35 to 0.36 and the alive walk-forward steps 0.74 to 0.82, since a combinatorial half is a sum of several pieces and dilutes the live ones. Comparisons are made between readings inside one slicing, on the same splits, with a bootstrap over histories that keeps the pairing.

*Table 6. Separation of alive splits by each reading, under two slicings.*

| AUC, alive vs rest | Combinatorial, S = 6 | Walk-forward, S = 6 | Combinatorial, S = 12 | Walk-forward, S = 12 |
|---|---:|---:|---:|---:|
| Champion: sign of the sum > 0 | 0.54 | 0.54 | 0.52 | 0.56 |
| Champion: percentile rank, plain | 0.82 | 0.87 | 0.81 | 0.87 |
| Champion: percentile rank, matched | 0.80 | 0.92 | 0.81 | 0.92 |
| Slice 10%: percentile rank, plain | 0.92 | 0.95 | 0.90 | 0.94 |
| Slice 10%: percentile rank, matched | 0.94 | 1.00 | 0.96 | 1.00 |
| Whole set: rank IC | 0.97 | 0.98 | 0.95 | 0.96 |
| *Slice minus champion, plain* | *+0.10 (0.06 to 0.15)* | *+0.09 (0.04 to 0.14)* | *+0.09 (0.06 to 0.13)* | *+0.08 (0.04 to 0.11)* |
| *Slice minus champion, matched* | *+0.14 (0.09 to 0.19)* | *+0.08 (0.04 to 0.13)* | *+0.15 (0.12 to 0.18)* | *+0.08 (0.05 to 0.12)* |

The last rows are paired differences with 95% intervals over histories. Pooling splits across 60 random histories per size and resampling whole histories in pairs for the two readings, the same differences are +0.04 to +0.05 (plain) and +0.08 to +0.09 (matched) per cell, and every interval excludes zero, in both slicings and at both sizes. The sign's AUC is 0.52 to 0.56 on the fixed chain and 0.61 to 0.66 on the random designs.

*Operating points.* Thresholds put on null chains (no ordering anywhere, random levels) at the level reached by 5% of null splits give, for the plain readings, this: the champion's percentile rank flags 35% to 41% of alive splits with 5% to 9% false alarms on splits with no ordering, the slice's percentile rank flags 57% to 70% with 2% to 9% (both sizes and both slicings). The matched slice flags 97% to 100% of alive splits, but its false alarms on splits with no ordering are 12% to 24%, against 5% on the null chains where the threshold was set; the cause was not isolated; one untested explanation is that combinatorial splits with no net ordering are often mixtures of live and inverted pieces whose effects cancel. The whole-set rank IC is at least as good as the slice in the AUC on the fixed chain (0.95 to 0.98) and slightly below the plain slice on the random designs (0.91 to 0.92 against 0.92 to 0.94), where at the null-calibrated threshold it flags only 9% to 59% of alive splits. The slice is therefore not claimed to beat the whole-set reading: on this testbed the two read the same ordering, and the slice is the group the rule would trade.

*A number averaged over splits depends on the mix of splits.* A mean over a mixture depends on the mixture weights, and the two slicings measure different things: a combinatorial half sums several pieces and dilutes inverted ones, so it measures persistence between half-histories, not step-to-step portability. At S = 12, 74% of the combinatorial splits are alive against 45% of the walk-forward steps. The share of splits with the champion below the median is 0.07 against 0.28 on the same world. The share for the slice reading moves in the same way (0.09 against 0.37) and so does the mean rank IC (0.58 against 0.27). It is the mix, not the reading, that moves the number. A single average over mixed splits, for any reading, hides the dead and inverted steps; a table of steps does not (rows for S = 6: percentile rank of the champion 95, 83, 11, 55, 74 and of the slice 93, 81, 13, 52, 69 on steps alive, alive, inverted, none, none).

*Combinatorial splits are few observations in many copies.* They share pieces. At S = 12 the 924 splits give a below-median share whose SD across histories is 0.042. Independent splits with the probabilities the splits actually have would give 0.007, a design effect of about 39, or about 24 independent splits (95% interval 13 to 38, from 30 histories). At S = 6 the 20 splits behave like 9 (5 to 14). These effective counts describe this statistic and chain.

Only walk-forward slicing gives a path. At S = 6 the sum over the five test pieces is +209 for the average candidate, +336 for the champion of each step, +296 for the top-10% mean and +742 for an oracle that knew the best candidate in each piece. The slice is a reading, not a better way to trade.

The truth is a latent link with a conventional cut; with the cut at ρ > 0.5 (combinatorial, S = 12) the slice still beats the champion (plain 0.76 against 0.67, matched 0.78 against 0.67). The matched statistics reach AUC near 1.00 partly because the testbed carries the period level through trade count and matching removes exactly that channel (4.7, 4.8).

### 4.7 The frequency channel

On the same chains, with one segment as test and the other five as training (30 chains), the below-median indicator is computed on three measures, the same measure used IS to choose the champion and OOS to place it. The sum is the total of the outcomes, average trade is the sum divided by trades, and the t-statistic divides by the square root of trades. Ties use average ranks. On the weak segment with ordering preserved the indicator fires in 7 of 30 chains on the sum, 0 of 30 on average trade and 2 of 30 on the t-statistic. On the strong segment with no ordering it fires in 6 of 30 on the sum, 18 of 30 on average trade and 12 of 30 on the t-statistic. On the sum the indicator fires on a weak segment where the ordering is alive, and on the segment without ordering it fires in 6 of 30 instead of roughly half, because frequency lifts the selected name's percentile rank to 72. On average trade it behaves as it should: silent where the ordering is alive, near half where there is none.

A controlled generator fixes the skill, varies the level, and scales the spread of trade counts (200 worlds per spread). With no frequency spread the three measures coincide and the level does not move the indicator. With the testbed's spread and no ordering the indicator on the sum runs from 96% on the weakest segment to 10% on the strongest, and on average trade it stays between 46% and 52%. At twice the spread the sum runs from 100% to 2%. With ordering 0.8 on the weakest segment the sum's indicator fires in 62% of worlds at twice the spread, while average trade fires in 0%. The slice moves too: with no ordering its percentile rank on the sum is 24 on the weakest segment and 73 on the strongest, and on average trade it is 51 and 50. Averaging the slice does not remove the frequency channel; changing the measure does.

This is a statement about this generator, where the only level channel is trade count and outcomes are ±1, so average trade is neutral by construction. It is a property of the sum, not of the PBO framework, and it does not say that a per-trade measure removes the level on other generators or on historical sets, where trade count is often the behaviour the rule selected.

### 4.8 What the testbed assumes

Two features favour the method: the level acts on the sum only through trade count, and trade count is tied to the cluster. Variants of the generator test both.

*Table 7. Generator variants.*

| Generator variant | Weak, ordering preserved: slice / matched rank IC / sign of 30 | Inversion | No ordering, middle | No ordering, strong | Null M of 100: slice / rank IC |
|---|---:|---:|---:|---:|---:|
| base | 30 / 30 / 15 | 0 / 0 / 10 | 4 / 3 / 14 | 1 / 0 / 30 | 7 / 10 |
| second level channel, s = 0.5 | 20 / 29 / 6 | 0 / 0 / 0 | 3 / 2 / 15 | 0 / 0 / 30 | 7 / 7 |
| second level channel, s = 1.0 | 0 / 3 / 4 | 0 / 0 / 0 | 2 / 2 / 14 | 0 / 0 / 29 | 6 / 7 |
| OOS trade count ±30% | 29 / 30 / 14 | 0 / 0 / 10 | 2 / 1 / 19 | 0 / 0 / 30 | 6 / 9 |

A second channel, in which each candidate has its own sensitivity to the level shift, removes the weak-ordering reading on the weak segment: 20 of 30 at s = 0.5 and 0 of 30 at s = 1.0 against 30 of 30. Matching on trade count does not fix it and none of the tested measures restores the truth. The error goes toward missing a live ordering, not toward false alarms. A ±30% change of trade count between IS and OOS does not break the method. Whether real sets have a second channel is not known. Tying trade count to the cluster narrows the null at small cluster counts; the dependence of the thresholds on clustering is in the supplement.
## 5. Historical illustrations

### 5.1 What was frozen

Three implementations from two strategy families supply 37 primary windows and 107,746 paired candidate records. Each row links the same candidate across training and test. Rank by training net result, retain the winner and the nearest integer to 10% of the set, and evaluate both on the next test. Report unannualized period totals. For the matched columns, bin by training trade or entry counts using decile boundaries with rightward assignment at a boundary. Repeated counts can leave bins empty. Rank within the resulting occupied bins. The matched columns keep the same selected candidates.

The choice of examples followed inspection. These histories were used in research and their grids reflect that history. Freezing the membership inside a step does not remove research selection across steps. Training histories overlap, instruments share dates and the last tests can be shorter. The supplement reports every window, including adverse outcomes. None receives a simulation label.

**Units and comparability.** The tables report dimensionless summaries of each original selection rule. In A the target risk budget is 500 account dollars per trade. Dividing aggregate net profit by 500 preserves the ordering and gives budget multiples. Volume rounding and minimum order size can make the actual initial stop exposure differ from the budget. B sizes from available margin and leverage. Its stop distance varies with price or volatility. The archived totals for A and B cannot identify the sum of individual net profits divided by their respective initial stop exposures. C uses that trade-level convention. The cross-system comparison concerns rank patterns. It does not impose identical position sizing or risk normalization.

### 5.2 Index and perpetual contract examples

**System I (A1, A2).** Two index instruments use server minute bars, zero explicit commission and fixed spread settings of 2 and 3 respectively. Expanding training starts on 23 February 2024. The recorded test start falls three calendar days after the training endpoint. A training validity flag removes 84 of 83,700 rows across the six original pairs. No test return is used to screen candidates. In the third A1 pair three non-optimized inputs differ across the boundary. We exclude that pair and its 13,470 retained rows. The other five pairs agree on stored parameters. Aggregate platform passes cannot establish the intrabar sequence or independently verify parameter assignment beyond the recorded pass identifier.

**System II (B14).** A perpetual swap implementation uses one-minute exchange candles, two position slots and the same 1,000 configurations drawn from a 4,325-cell grid for all 12 steps. The event-driven base execution model includes fees, funding and execution friction. We use the base run on both sides, without selecting a risk overlay or filtering for risk-limit compliance. Training expands from 22 February 2020 up to each January or July boundary in 2021–26. Testing starts 14 days after that boundary and ends at the next boundary or 7 October 2026, exclusive. B30 delays the start to day 30 and retains the end. Earlier observations, including the delay, may warm indicators. The delay excludes trades during that interval. Separate simulations close outstanding trades at the end of each tape.

*Table 8. Five paired index windows and two selected perpetual contract windows.*

| Window | N | Positive % | Sign | Rank | Slice | IC | M rank | M slice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 1 | 13484 | 91.03 | +1 | 93.55 | 74.96 | 0.30 | 94.38 | 72.29 |
| A1 2 | 13498 | 94.32 | +1 | 41.64 | 55.85 | 0.16 | 41.67 | 54.79 |
| A2 1 | 14388 | 59.35 | +1 | 52.10 | 53.43 | 0.03 | 66.42 | 59.93 |
| A2 2 | 14376 | 81.65 | +1 | 87.51 | 55.27 | 0.07 | 90.47 | 53.35 |
| A2 3 | 14400 | 52.93 | −1 | 1.63 | 18.19 | -0.20 | 0.98 | 19.34 |
| B14 2021H1 | 1000 | 51.90 | +1 | 91.30 | 68.55 | 0.27 | 94.00 | 71.58 |
| B14 2023H2 | 1000 | 68.10 | −1 | 3.60 | 20.75 | -0.22 | 9.80 | 22.50 |

Positive % is the share of candidates with a strictly positive test result. Sign is the sign of the test result of the training winner. Rank and Slice give the winner's percentile and the median percentile of the frozen group. IC is the full-set rank correlation. M denotes count matching. The supplement reports totals with their units.

In A1 step 2, 94.32% of candidates earn a profit. The profitable winner finishes at percentile 41.64, below both the mean and median in test profit. In B14 the first half of 2021 has a negative mean and a high-ranked winner. In the second half of 2023 the set mean is positive while both selected readings are low. Delaying the start to day 30 gives winner and slice percentiles of 87.5 and 69.0 in the former case and 4.0 and 19.7 in the latter. The shorter tests share most of their observations with the originals.

### 5.3 When the winner and the group disagree

**System III (C1, C2).** A short-only adaptation of the second family uses two single-stock futures series, one-minute contract bars and two slots. Each series contributes ten half-year tests starting in 2022 and ending before 26 December 2026. A rolling 18-month history reserves its first 90 days for benchmark calibration. Scoring ends 14 days before the boundary. Testing starts at the boundary with an empty book. Contract coverage interrupts some periods. Positions are marked at the last available close before each cut. The 1,280 cells vary entry delay, window length, stop and target. All met the training minimum of 50 entries and 10 in each of two sessions.

One R equals the entry-to-stop distance for that trade. C subtracts three price points per trade. F also subtracts 0.000198 times the sum of entry and exit prices before scaling by risk. D changes the question to performance relative to a scheduled short benchmark with session-specific participation calibrated from prior data. It ranks by training excess R per covered day and evaluates total test excess R. Each definition selects its own winner and group.

*Table 9. Two futures windows under three score definitions.*

| Window | N | Positive % | Sign | Rank | Slice | IC | M rank | M slice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 2025H1 | 1280 | 55.16 | +1 | 98.91 | 29.41 | 0.05 | 97.71 | 31.27 |
| F C1 2025H1 | 1280 | 30.55 | +1 | 90.08 | 31.91 | 0.23 | 90.84 | 33.72 |
| D C1 2025H1 | 1280 | 19.22 | −1 | 77.34 | 22.46 | -0.12 | 76.34 | 23.54 |
| C2 2025H2 | 1280 | 67.42 | −1 | 1.80 | 79.34 | 0.52 | 4.58 | 78.01 |
| F C2 2025H2 | 1280 | 59.06 | −1 | 2.27 | 89.57 | 0.70 | 4.58 | 86.29 |
| D C2 2025H2 | 1280 | 46.17 | −1 | 10.94 | 41.68 | 0.35 | 12.33 | 44.59 |

Columns follow Table 8. For D, positive means beating the scheduled benchmark. In C1 the winner is near the top while most of the selected group falls below the median. In C2 a near-bottom winner masks a group with median rank 79.34 and an IC of 0.52. Count matching and the additional fee preserve both contrasts. The benchmark changes the second interpretation. The D C2 group reaches only 41.68, so its advantage against the candidate universe under the original score does not extend to this relative score.

## 6. Scope of the evidence

The simulation supplies a latent ordering against which readings can be evaluated. Historical windows supply only observed ranks. A high slice rank can arise from common exposure among related rules. A low rank can arise from adverse exposure in a short period. Neither observation identifies a mechanism. No test of independence across candidates or windows is assumed. The simulated cutoffs have no trading interpretation here.

Agreement with saved pass totals and checkpoint hashes establishes traceability. It cannot rule out every error in signals, contract rolls or fill assumptions. Minute bars leave the ordering of intrabar events uncertain. The futures calculation uses a common point convention and does not establish realizable returns under historical contract specifications. The base perpetual experiment does not establish compliance with a portfolio mandate.

## 7. Reading a step

First report the set mean and the proportion profitable. Then locate the winner and the frozen group within that distribution. Examine the full decile profile to see whether a local contrast extends through the ranking. Finally, compare the same selections within trade-count bins. A change after matching motivates an exposure check. It cannot by itself identify why performance changed. Report a different score as a separate exercise, since it can select different candidates.

## 8. Conclusion

A walk-forward step can answer three distinct questions. Where did the winner finish? Where did its training peers finish? How much ordering remained across the set? The simulation quantifies the benefit of reading a group under specific dependence and exposure assumptions. The historical cases show what a single winning or losing result can conceal. The readings complement PBO and do not prescribe a selection threshold.

## Declarations

**Declarations of interest.** The author reports no conflicts of interest. The author alone is responsible for the content and writing of the paper.

**Funding.** The author received no external funding for this work.

**Use of AI.** The method, the design of the testbed, the hypotheses and claims, and all decisions about content and submission are the author's. Claude Sonnet 5.5 (Anthropic, used through Claude Code) and Grok 4.7 (xAI, used in Cursor), together with other models in earlier stages of the work, were used for: writing and debugging the code of the library, the testbed and the experiments; drafting and editing the text; translating the text; discussing the structure of the argument; and simulated referee reports. OpenAI Codex also assisted with the data audit, recalculation, drafting and preparation of the revised supplement. Responsibility for the content rests with the author.

**Data and code.** The supplement provides simulation scripts, saved outputs, anonymous candidate tables and code to reproduce the historical readings. Proprietary signals, execution engines and underlying market feeds are outside the release. Independent reproduction starts at the paired candidate level.

## Table and figure legends

Table 1. The three readings.
Table 2. Five configurations: the sign, the percentile rank of the selected candidate and the slice.
Table 3. Sign and slice as a function of the OOS level, weak after strong.
Table 4. Mean OOS sum of ten slices of the set, ordered by the IS score.
Table 5. Chains of six segments.
Table 6. Separation of alive splits by each reading, under two slicings.
Table 7. Generator variants.
Table 8. Five paired index windows and two selected perpetual contract windows.
Table 9. Two futures windows under three score definitions.

Figure 1. Share of replicates in which the reading matched the preset ordering, as a function of OOS period level.

## References

Bailey, D. H., Borwein, J. M., López de Prado, M., & Zhu, Q. J. (2017). The probability of backtest overfitting. *Journal of Computational Finance, 20*(4), 39–70. https://doi.org/10.21314/jcf.2016.322

Bailey, D. H., & López de Prado, M. (2014). The deflated Sharpe ratio: Correcting for selection bias, backtest overfitting, and non-normality. *Journal of Portfolio Management, 40*(5), 94–107. https://doi.org/10.3905/jpm.2014.40.5.094

Daniel, K., Grinblatt, M., Titman, S., & Wermers, R. (1997). Measuring mutual fund performance with characteristic-based benchmarks. *Journal of Finance, 52*(3), 1035–1058. https://doi.org/10.1111/j.1540-6261.1997.tb02724.x

Grinold, R. C., & Kahn, R. N. (2000). *Active portfolio management* (2nd ed.). McGraw-Hill.

Hansen, P. R. (2005). A test for superior predictive ability. *Journal of Business & Economic Statistics, 23*(4), 365–380. https://doi.org/10.1198/073500105000000063

Harvey, C. R., & Liu, Y. (2015). Backtesting. *Journal of Portfolio Management, 42*(1), 13–28. https://doi.org/10.3905/jpm.2015.42.1.013

López de Prado, M. (2018). *Advances in financial machine learning*. Wiley.

Romano, J. P., & Wolf, M. (2005). Stepwise multiple testing as formalized data snooping. *Econometrica, 73*(4), 1237–1282. https://doi.org/10.1111/j.1468-0262.2005.00615.x

White, H. (2000). A reality check for data snooping. *Econometrica, 68*(5), 1097–1126. https://doi.org/10.1111/1468-0262.00152
