# Selection Procedure Portability · v3

[Zenodo v3](https://doi.org/10.5281/zenodo.25721526) · [English PDF](https://zenodo.org/records/25721526/files/SPP-v3-en.pdf) · [Supplement ZIP](https://zenodo.org/records/25721526/files/Supplement.zip) · [Interactive simulation](https://matthew-kiriakov.github.io/selection-procedure-portability/spp-interactive.html) · [Explore 37 windows](https://matthew-kiriakov.github.io/selection-procedure-portability/history.html)

Kiriakov, M. (2026). *Selection Procedure Portability: three readings of one out-of-sample step* (v3). Zenodo. [10.5281/zenodo.25721526](https://doi.org/10.5281/zenodo.25721526)

The supplement contains 107,746 paired candidate records. Each of the 37 primary windows contributes one row to the main table. The other 52 rows are sensitivity checks.

Version 3 supersedes the historical examples in versions 1 and 2. We exclude the third A1 pair because fixed settings changed. The previous B batch calculation could use future exits when allocating slots. We withdraw those B results and replace them with event-driven estimates. The new C examples are retrospective.

The primary series comprises 5 index, 12 perpetual and 20 futures windows. The 52 sensitivity rows reuse histories. The matched readings preserve selection and rank within training-count bins. A uses budget multiples only as an auxiliary scale. B retains money amounts. C measures stop-distance multiples. Cross-system comparisons use dimensionless statistics. The historical examples establish no trading threshold.

Earlier releases for provenance only · [v1](https://doi.org/10.5281/zenodo.23324761) · [v2](https://doi.org/10.5281/zenodo.23454958).

[English paper](Selection%20Procedure%20Portability.md) · [Краткая русская редакция](Selection%20Procedure%20Portability.ru.md) · [Simulation](spp-interactive.html) · [Window tables](Supplement/Window_tables.md) · [Primary CSV](Supplement/historical/primary37.csv)

Download [the window explorer](history.html) and open it locally. On GitHub Pages use [the hosted explorer](https://matthew-kiriakov.github.io/selection-procedure-portability/history.html).

## Reproduce the results

Install dependencies with `pip install -r requirements.txt`. From the project root run `python Supplement/historical/reproduce.py` to rebuild the 89 rows in results.csv. See [the supplement](Supplement/README.md) for units, calendar conventions and simulation order. For replication use its frozen code. The scripts directory at the root retains the original demonstration library.

## Read a table

The library is `scripts/spp/` (NumPy only). It does not download prices or run a backtest. From `scripts/`:

```python
import numpy as np
from spp import gap_matched, selection_report, top_index

# 20 candidates. Weak test period, in-sample order kept.
train_score = np.arange(20, 0, -1, dtype=float)
test_values = -5.0 * np.arange(1, 21)
trade_count = np.array(
    [300, 450, 310, 440, 320, 430, 330, 420, 340, 410,
     350, 400, 360, 390, 370, 380, 305, 445, 315, 435],
    dtype=float,
)

chosen = top_index(train_score, 0.10)
report = selection_report(train_score, test_values, fraction=0.10)
matched = gap_matched(test_values, chosen, trade_count)

print(report["champion_value"], report["champion_place"])
print(report["place"], report["gap_exact"])
print(matched["gap_matched"])
```

This prints:

```
-5.0 95.0
92.5 45.0
40.0
```

The champion is in the red, so the usual walk-forward sign is a minus. The frozen top 10% still sit at the top of the set (`place` 92.5). The third number is the trade-count-matched gap: a side reading, not a replacement for the sum.

`train_score`, `test_values` and `trade_count` must be the same length and the same row order. Details are in [scripts/spp/README.md](scripts/spp/README.md).

## License

The [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) grant for Zenodo v3 covers only the English article `SPP-v3-en.pdf`. It excludes `Supplement.zip` and `CHANGELOG.md`. The repository’s [MIT license](LICENSE) covers `scripts/`. Separate licenses remain in effect.
