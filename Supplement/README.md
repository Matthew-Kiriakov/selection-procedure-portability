# Selection Procedure Portability | Anonymous supplement

Start with Window_tables.pdf. All tables are also in Markdown. The historical analysis and the simulation have separate inputs.

## Historical reproduction

From the directory containing this file, run the following in a Python environment with NumPy and pandas.

    python historical/reproduce.py

This overwrites historical/results.csv. The 89 rows comprise 37 primary steps, 12 delayed-start tests, 20 benchmark-relative tests and 20 fee variants. Only the first set counts toward 107,746 primary candidate records. Variants reuse histories. The selected rows in article Tables 8 and 9 are identified by their file stems with underscores displayed as spaces.

Each file under historical/data contains one row per paired configuration. IS gives the score and OOS gives the outcome. The trades column records the platform trade count for A or accepted training entries for B and C. Identifiers and parameter values are withheld. Row order is anonymous and breaks ties within a file. Never join separate files by row. Rank from worst to best, starting at zero, multiply by 100 and divide by set size. TopN rounds N/10 to the nearest integer. Sort IS stably and take its last TopN rows. The last row is the winner. Matched ranks repeat this procedure for the OOS rank denominator within training-count bins while leaving membership intact.

Mean and PositivePct describe all test results. Champion and Rank describe the winner. TopMean and TopRank are the group mean outcome and median percentile. IC uses ordinal ranks. MatchedRank and MatchedTop are the conditional percentiles. MatchedExcessSD averages group outcomes net of their bin means and divides by the population standard deviation of OOS. The suffix _mid uses average tied ranks with membership unchanged. D1 through D10 are OOS means by IS rank, best first, using nearly equal groups. D1 may differ in size from TopN.

## Time and execution

Calendar dates appear in historical/calendar.csv. A gives platform timestamps as exported, with no inference about inclusive end bars. B and C use half-open intervals in UTC and Moscow time respectively. F and D inherit the matching C calendar. Coverage.csv (lower-case filename) lists C calendar days retained in the accounting grid, including non-trading days. It does not assert continuous minute coverage. Missing spans are omitted. Each separate span starts flat.

- A1 and A2 are minute-bar index simulations. Totals are native account amounts. Training-only validity exclusions are recorded in Removed. A1_3 changes three fixed settings and is excluded from all primary interpretations. Pass aggregates do not contain a full execution tape.
- B14 and B30 use one-minute perpetual swap data and account-currency totals. The number gives the delay after the training endpoint. Indicator warm-up may include observations before the test start. The execution clock checks capacity before settling same-minute exits, applies a spread buffer at targets and marks unresolved positions at the terminal close with market friction. The full fixed base panel is retained regardless of risk flags.
- C1 and C2 are short futures models. The score window starts 90 days after CalibrationStart. Training ends 14 days before TestStart. For the strategy, entry uses the next available minute open after a signal, within five minutes and before session limits. A stop gap uses the open and a target gap uses the target. An ambiguous intrabar crossing uses the stop first. Intrabar exits free capacity at minute end. Positions reaching a cut are valued at the last close strictly before it. Coverage is shorter in 2022 H1 and 2024 H1. Three points per trade are deducted before dividing by initial stop distance. F adds the proportional fee specified in the paper. These are research units under uniform point assumptions.
- D subtracts the expected scheduled-short result estimated with 256 participation draws and two slots. Session probabilities use the first 90 days for the training comparison and the whole pre-gap history for the test comparison. D uses training excess per covered calendar day and test excess in total R. A different score changes selections. No D result enters C.

The archive supports independent calculation from the paired records. It omits trading code, raw market data and author-specific paths. It cannot regenerate fills. The examples were selected retrospectively.

## Simulation

Under code/scripts, run individual study files with Python from that directory. The package spp contains the measurement functions. See spp/README.md for seeds. Saved study outputs are included. Some reports were translated for readability. Running scripts can overwrite them, so use a separate copy. The figure script also needs Matplotlib.

| Article material | Study file stem under code/scripts |
|---|---|
| Generator and configurations | spp_catalog_six |
| Null cutoffs, group size, power | spp_worlds_study |
| Cluster sensitivity | spp_cluster_study, spp_clusternull_study, spp_cluster_decoupled |
| Decomposition and figure | spp_baseline_study, spp_plot_article |
| Levels and deciles | spp_shift_study, spp_ladder_study |
| Chains and slicing | spp_ribbon_study, spp_cscv_vs_walkforward |
| Frequency and heterogeneous exposure | spp_neutral_metric_study, spp_robust_study |

Use the stored sum/netm/10 pair in spp_worlds_study/thresholds.json for the matched null cutoffs. The simulation thresholds never classify historical steps.

## Units and comparison

historical/primary37.csv contains dimensionless readings. MeanSign and WinnerSign use −1, 0 and +1. PositivePct counts strictly positive outcomes. The full results.csv also records ISUnit and Unit (test). Files A and B retain their native account amounts. The three A-only columns ending in _Rbudget divide the corresponding total by 500. For any A candidate the same conversion applies separately to IS and OOS. The script verifies unchanged ordering and tie counts for both columns. Blank budget fields mean unavailable or inapplicable.

For a linear instrument let initial stop exposure be absolute entry-to-initial-stop distance times executed quantity and point value in the outcome currency. A trade contributes its net result after costs divided by this positive exposure. Sum these ratios for period R. This is available for C and F under their model assumptions. D measures a difference of two such results. In A, sizing rounds down and enforces a minimum. In B, two slots share available margin, with percentage and volatility stops. Checkpoint totals lack trade-specific exposures. Never substitute budget multiples for trade-level R or compare native profit levels between systems.
