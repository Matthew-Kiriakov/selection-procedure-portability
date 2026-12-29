"""Slicing x reading: combinatorial splits and expanding walk-forward, champion reading and slice reading.

Built on spp_catalog_six.py. One chain of S pieces is cut two ways:

  cscv   every way to put S/2 of the S pieces on train and the rest on test
         (C(S, S/2) splits, train may lie after test, as in CSCV of Bailey et al.)
  seq    expanding walk-forward: train is pieces 1..k, test is piece k+1

and every split is read two ways: the champion (best train sum, its place on test, the sign of its
sum) and the frozen top 10% (plain and trade-count-matched median place, matched gap); also the rank
link of the whole table.

Truth is known from the generator. A piece has an order coefficient alpha against a shared edge.
For a split the latent link between the train sum and the test sum is

    rho = A_tr * A_te / sqrt((A_tr^2 + V_tr) * (A_te^2 + V_te)),

A = sum of alphas on the side, V = sum of (1 - alpha^2). A split is "alive" if rho > 0.25,
"inversion" if rho < -0.25, otherwise "none". The 0.25 is a convention.

The two slicings test different problems (a combinatorial test side is a sum of several pieces and its
rho is smaller), so the separation of the same statistic is NOT compared across slicings. Comparisons are
made across readings inside one slicing, on the same splits, with paired bootstrap over histories.

Parts:
  fixed    30 histories of the article's chain (S = 6) and of the chain repeated (S = 12)
  random   60 random chain designs per size (alpha and shift drawn per piece)
  null     60 null chains (all alpha = 0) to put a 5% false-alarm threshold on each statistic

Seeds 31000-31029 (fixed), 32000-32059 (random), 33000-33059 (null) are used by no other script.

    python scripts/spp_cscv_vs_walkforward.py
"""

from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import spp_catalog_six as c  # noqa: E402
from spp.measure import gap_matched, places, places_matched, spearman, top_index  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "spp_cscv_vs_walkforward"
SEED_FIXED, SEED_RANDOM, SEED_NULL = 31000, 32000, 33000
N_FIXED, N_RANDOM, N_NULL = 30, 60, 60
WORKERS = 6
SIZES = (6, 12)
RHO_CUT = 0.25
BOOT = 400

STATS = ["champ_pos", "champ_place", "champ_placem", "slice_place", "slice_placem", "gap_m", "rho_all"]
NAME = {
    "champ_pos": "champion: sign of the sum > 0",
    "champ_place": "champion: place, plain",
    "champ_placem": "champion: place, equal frequency",
    "slice_place": "top 10%: place, plain",
    "slice_placem": "top 10%: place, equal frequency",
    "gap_m": "top 10%: gap, equal frequency",
    "rho_all": "whole table: Spearman",
}
PAIRS = (("champ_place", "slice_place", "plain"), ("champ_placem", "slice_placem", "equal frequency"))
LEVELS = [c.SHIFT_STRONG, c.SHIFT_WEAK, c.SHIFT_STRONG_INVERTED, c.SHIFT_FLAT_MEDIUM, c.SHIFT_FLAT_STRONG]
ALPHAS = [1.0, 0.82, 0.78, 0.4, 0.0, -0.72]
LABELS = ["alive", "none", "inversion"]


def chain_spec(size: int) -> list[tuple[float, float]]:
    return (list(c.CHAIN) * (size // len(c.CHAIN)))[:size]


def random_spec(seed: int, size: int) -> list[tuple[float, float]]:
    rng = np.random.default_rng(seed)
    return [(float(rng.choice(ALPHAS)), float(rng.choice(LEVELS))) for _ in range(size)]


def null_spec(seed: int, size: int) -> list[tuple[float, float]]:
    rng = np.random.default_rng(seed)
    return [(0.0, float(rng.choice(LEVELS))) for _ in range(size)]


def coupling(alphas: np.ndarray, tr: list[int], te: list[int]) -> float:
    a_tr, a_te = alphas[tr].sum(), alphas[te].sum()
    v_tr, v_te = np.sum(1 - alphas[tr] ** 2), np.sum(1 - alphas[te] ** 2)
    return float(a_tr * a_te / np.sqrt((a_tr ** 2 + v_tr) * (a_te ** 2 + v_te)))


def label_of(rho: float) -> int:
    if rho > RHO_CUT:
        return 0
    if rho < -RHO_CUT:
        return 2
    return 1


def read_split(nets, trades, tr, te) -> dict:
    n = len(nets[0])
    train = np.sum([nets[j] for j in tr], axis=0)
    test = np.sum([nets[j] for j in te], axis=0)
    pl = places(test)
    plm = places_matched(test, trades)
    champ = int(top_index(train, 1 / n)[0])
    chosen = top_index(train, 0.10)
    gm = gap_matched(test, chosen, trades)
    return {
        "champ_pos": float(test[champ] > 0),
        "champ_place": float(pl[champ]),
        "champ_placem": float(plm[champ]),
        "slice_place": float(np.median(pl[chosen])),
        "slice_placem": float(np.median(plm[chosen])),
        "gap_m": float(gm["gap_matched"]),
        "rho_all": float(spearman(train, test)),
        "champ_sum": float(test[champ]),
        "slice_mean": float(test[chosen].mean()),
        "test_mean": float(test.mean()),
        "oracle": float(test.max()),
    }


def history(args: tuple[int, list[tuple[float, float]]]) -> dict:
    seed, spec = args
    size = len(spec)
    alphas = np.array([a for a, _ in spec])
    nets, _avgs, trades, _assign, _ = c.build_chain(seed, spec)
    splits = {
        "cscv": [(list(tr), [j for j in range(size) if j not in tr])
                 for tr in combinations(range(size), size // 2)],
        "seq": [(list(range(k)), [k]) for k in range(1, size)],
    }
    out = {}
    for scheme, pairs in splits.items():
        rows = []
        for tr, te in pairs:
            rec = read_split(nets, trades, tr, te)
            rec["rho"] = coupling(alphas, tr, te)
            rec["label"] = label_of(rec["rho"])
            rows.append(rec)
        out[scheme] = {k: np.array([r[k] for r in rows]) for k in rows[0]}
    return out


def avg_ranks(x: np.ndarray) -> np.ndarray:
    _, inv, counts = np.unique(x, return_inverse=True, return_counts=True)
    cs = np.cumsum(counts)
    return ((cs - counts + 1 + cs) / 2.0)[inv]


def auc(pos: np.ndarray, neg: np.ndarray) -> float:
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    r = avg_ranks(np.concatenate([pos, neg]))
    return float((r[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def pooled(rows: list[dict], scheme: str) -> dict:
    return {k: np.concatenate([r[scheme][k] for r in rows]) for k in rows[0][scheme]}


def auc_cut(pool: dict, stat: str, cut: float = RHO_CUT) -> float:
    x, rho = pool[stat], pool["rho"]
    ok = np.isfinite(x)
    return auc(x[ok & (rho > cut)], x[ok & (rho <= cut)])


def boot(rows: list[dict], scheme: str, fn, rng: np.random.Generator) -> tuple[float, float, float]:
    point = fn(pooled(rows, scheme))
    vals = []
    for _ in range(BOOT):
        pick = rng.integers(0, len(rows), len(rows))
        v = fn(pooled([rows[i] for i in pick], scheme))
        if np.isfinite(v):
            vals.append(v)
    return float(point), float(np.quantile(vals, 0.025)), float(np.quantile(vals, 0.975))


def rho_table(rows: list[dict]) -> list[str]:
    L = [
        "| Slicing | Splits per history | Distinct rho values | Alive splits: rho min / median / max | Splits with rho in (0.1, 0.25] | Alive / none / inversion |",
        "|---|---:|---:|---|---:|---|",
    ]
    for scheme, name in (("cscv", "combinatorial"), ("seq", "walk-forward")):
        p = pooled(rows[:1], scheme)
        rho, lab = p["rho"], p["label"]
        al = rho[lab == 0]
        counts = [int(np.sum(lab == k)) for k in range(3)]
        L.append(
            f"| {name} | {len(rho)} | {len(np.unique(np.round(rho, 6)))} | "
            f"{al.min():.2f} / {np.median(al):.2f} / {al.max():.2f} | {np.mean((rho > 0.1) & (rho <= RHO_CUT)):.2f} | "
            f"{counts[0]} / {counts[1]} / {counts[2]} |"
        )
    return L + [""]


def contrast_table(rows: list[dict], rng: np.random.Generator, title: str) -> tuple[list[str], dict]:
    res: dict = {}
    L = [f"### {title}", ""]
    for scheme, name in (("cscv", "Combinatorial"), ("seq", "Walk-forward")):
        L += [
            f"**{name}** ({len(pooled(rows, scheme)['rho'])} splits)",
            "",
            "| Statistic | AUC, alive (rho > 0.25) vs rest | 95% interval | AUC at cut 0.5 | Spearman with rho |",
            "|---|---:|---|---:|---:|",
        ]
        res[scheme] = {}
        p = pooled(rows, scheme)
        for s in STATS:
            a, lo, hi = boot(rows, scheme, lambda q, s=s: auc_cut(q, s), rng)
            a5 = auc_cut(p, s, 0.5)
            ok = np.isfinite(p[s])
            sp = spearman(p[s][ok], p["rho"][ok])
            res[scheme][s] = {"auc": a, "ci": [lo, hi], "auc_cut05": a5, "spearman_rho": sp}
            L.append(f"| {NAME[s]} | {a:.3f} | {lo:.3f}–{hi:.3f} | {a5:.3f} | {sp:+.2f} |")
        L += ["", "Paired difference, slice minus champion, same splits (95% interval over histories):", ""]
        for champ, sl, tag in PAIRS:
            d, lo, hi = boot(rows, scheme, lambda q, champ=champ, sl=sl: auc_cut(q, sl) - auc_cut(q, champ), rng)
            res[scheme][f"diff_{tag}"] = {"diff": d, "ci": [lo, hi]}
            L.append(f"- {tag}: {d:+.3f} ({lo:+.3f} to {hi:+.3f})")
        L.append("")
    return L, res


def thresholds(null_rows: list[dict], scheme: str) -> dict:
    p = pooled(null_rows, scheme)
    return {s: float(np.quantile(p[s][np.isfinite(p[s])], 0.95)) for s in STATS if s != "champ_pos"}


def operating_table(rows: list[dict], null_rows: list[dict]) -> tuple[list[str], dict]:
    res: dict = {}
    L = [
        "Each statistic gets the threshold that 5% of null splits (no ordering anywhere, random levels) reach, per slicing. "
        "The cells are the share of splits at or above it, by the true link rho of the split: alive (rho > 0.25), "
        "weak (0.1 < rho <= 0.25), none (|rho| <= 0.1), inverted (rho < -0.1). Classes with no splits show a dash.",
        "",
    ]
    for scheme, name in (("cscv", "Combinatorial"), ("seq", "Walk-forward")):
        thr = thresholds(null_rows, scheme)
        p = pooled(rows, scheme)
        rho = p["rho"]
        masks = [rho > RHO_CUT, (rho > 0.1) & (rho <= RHO_CUT), np.abs(rho) <= 0.1, rho < -0.1]
        L += [
            f"**{name}**",
            "",
            "| Statistic | Threshold | Alive | Weak | None | Inverted |",
            "|---|---:|---:|---:|---:|---:|",
        ]
        res[scheme] = {}
        for s in STATS:
            if s == "champ_pos":
                dec = p[s] > 0.5
                tt = "> 0"
            else:
                dec = p[s] >= thr[s]
                tt = f"{thr[s]:.2f}" if s in ("gap_m", "rho_all") else f"{thr[s]:.0f}"
            r = [float(dec[m].mean()) if m.any() else float("nan") for m in masks]
            res[scheme][s] = {"threshold": thr.get(s), "rates": r}
            cells = ["–" if not np.isfinite(x) else f"{x:.2f}" for x in r]
            L.append(f"| {NAME[s]} | {tt} | " + " | ".join(cells) + " |")
        L.append("")
    return L, res


def aggregates(rows: list[dict]) -> tuple[list[str], dict]:
    aggs = [
        ("share of splits: champion place < 50 (PBO-style)", lambda d: np.mean(d["champ_place"] < 50)),
        ("share of splits: top-10% place (equal frequency) < 50", lambda d: np.mean(d["slice_placem"] < 50)),
        ("share of splits: champion sum <= 0", lambda d: np.mean(d["champ_sum"] <= 0)),
        ("mean Spearman of the whole table", lambda d: np.mean(d["rho_all"])),
        ("share of splits that are truly alive", lambda d: np.mean(d["label"] == 0)),
    ]
    L = [
        "| Statistic | Combinatorial mean | SD over histories | Walk-forward mean | SD over histories |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, fn in aggs:
        cells = []
        for scheme in ("cscv", "seq"):
            v = np.array([fn(r[scheme]) for r in rows])
            cells += [f"{v.mean():.3f}", f"{v.std():.3f}"]
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    # design effect of the PBO-style share under combinatorial splitting
    n_split = len(rows[0]["cscv"]["label"])
    ind = np.array([r["cscv"]["champ_place"] < 50 for r in rows], dtype=float)  # histories x splits
    p_i = ind.mean(axis=0)
    share = ind.mean(axis=1)
    var_indep = float(np.sum(p_i * (1 - p_i)) / n_split ** 2)
    k = len(rows)
    v = float(share.var(ddof=1))
    deff = v / var_indep if var_indep > 0 else float("nan")
    chi_lo = _chi2_quantile(0.025, k - 1)
    chi_hi = _chi2_quantile(0.975, k - 1)
    v_lo, v_hi = (k - 1) * v / chi_hi, (k - 1) * v / chi_lo
    res = {
        "splits": n_split, "sd_independent": float(np.sqrt(var_indep)), "sd_actual": float(np.sqrt(v)),
        "design_effect": deff, "effective_n": n_split / deff,
        "effective_n_interval": [n_split / (v_hi / var_indep), n_split / (v_lo / var_indep)],
    }
    L += [
        "",
        f"PBO-style share under combinatorial splitting, {n_split} splits: SD over histories {np.sqrt(v):.4f}; "
        f"SD if the splits were independent, allowing for different probabilities per split, {np.sqrt(var_indep):.4f}; "
        f"design effect {deff:.1f}, so about {res['effective_n']:.0f} independent splits "
        f"(95% interval {res['effective_n_interval'][0]:.0f}–{res['effective_n_interval'][1]:.0f}, from the spread over {k} histories).",
        "",
    ]
    return L, res


def _chi2_quantile(q: float, df: int) -> float:
    # Wilson-Hilferty approximation; enough for an interval on a variance
    z = {0.025: -1.959964, 0.975: 1.959964}[q]
    return df * (1 - 2 / (9 * df) + z * np.sqrt(2 / (9 * df))) ** 3


def stitched(rows: list[dict]) -> tuple[list[str], dict]:
    champ = np.array([r["seq"]["champ_sum"].sum() for r in rows])
    sl = np.array([r["seq"]["slice_mean"].sum() for r in rows])
    uni = np.array([r["seq"]["test_mean"].sum() for r in rows])
    orc = np.array([r["seq"]["oracle"].sum() for r in rows])
    L = [
        "| Average candidate | Champion at each step | Top-10% mean at each step | Oracle (best candidate in each test piece) |",
        "|---:|---:|---:|---:|",
        f"| {uni.mean():+.0f} | {champ.mean():+.0f} | {sl.mean():+.0f} | {orc.mean():+.0f} |",
        "",
        f"Share of the distance from the average candidate to the oracle covered by the champion path: "
        f"{np.mean((champ - uni) / (orc - uni)):.3f}; by the top-10% path: {np.mean((sl - uni) / (orc - uni)):.3f}.",
        "",
    ]
    return L, {"avg": float(uni.mean()), "champion": float(champ.mean()), "slice": float(sl.mean()), "oracle": float(orc.mean())}


def steps_table(rows: list[dict], size: int) -> list[str]:
    L = [
        "| Test piece | Truth | Test level (mean of all) | Champion sum > 0 | Champion place, plain | Champion place, equal frequency | Top-10% place, plain | Top-10% place, equal frequency | Top-10% gap, equal frequency |",
        "|---:|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for k in range(size - 1):
        f = lambda key: np.array([r["seq"][key][k] for r in rows])  # noqa: E731
        L.append(
            f"| {k + 2} | {LABELS[int(f('label')[0])]} | {f('test_mean').mean():+.1f} | {f('champ_pos').mean():.2f} | "
            f"{f('champ_place').mean():.0f} | {f('champ_placem').mean():.0f} | {f('slice_place').mean():.0f} | "
            f"{f('slice_placem').mean():.0f} | {f('gap_m').mean():+.1f} |"
        )
    return L + [""]


def run(pool: ProcessPoolExecutor, jobs: list) -> list[dict]:
    return list(pool.map(history, jobs, chunksize=1))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    results: dict = {}
    rep = [
        "# Slicing x reading",
        "",
        f"Fixed chain: {N_FIXED} histories per size, seeds {SEED_FIXED}–{SEED_FIXED + N_FIXED - 1}. Random designs: {N_RANDOM} per size, "
        f"seeds {SEED_RANDOM}–{SEED_RANDOM + N_RANDOM - 1}. Null chains: {N_NULL} per size, seeds {SEED_NULL}–{SEED_NULL + N_NULL - 1}. "
        "2,500 candidates, generator of spp_catalog_six. The S = 6 chain is the article's chain; S = 12 repeats it twice. "
        f"Truth of a split: latent link rho of train sum and test sum; alive above {RHO_CUT}, inversion below -{RHO_CUT}.",
        "",
        "AUC: probability that a randomly taken alive split has a higher value of the statistic than a randomly taken split that is not alive "
        "(0.5 is a coin). The separation is not compared across slicings: the two cuts test different problems (see the rho tables).",
        "",
    ]
    rng = np.random.default_rng(SEED_FIXED)
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        for size in SIZES:
            fixed = run(pool, [(SEED_FIXED + i, chain_spec(size)) for i in range(N_FIXED)])
            rand = run(pool, [(SEED_RANDOM + i, random_spec(SEED_RANDOM + i, size)) for i in range(N_RANDOM)])
            null = run(pool, [(SEED_NULL + i, null_spec(SEED_NULL + i, size)) for i in range(N_NULL)])
            print(f"S={size}: histories done in {time.time() - t0:.0f} s", flush=True)
            res: dict = {"size": size}
            rep += [f"## S = {size} pieces", "", "### Truth of the splits (fixed chain)", ""] + rho_table(fixed)
            L, res["fixed"] = contrast_table(fixed, rng, "Fixed chain: readings on the same splits")
            rep += L
            rep += ["### Fixed chain: operating points at a 5% null false-alarm rate", ""]
            L, res["operating"] = operating_table(fixed, null)
            rep += L
            L, res["random"] = contrast_table(rand, rng, "Random chain designs: readings on the same splits")
            rep += L
            rep += ["### Averages over splits (fixed chain)", ""]
            L, res["aggregates"] = aggregates(fixed)
            rep += L
            rep += ["### Walk-forward step by step (fixed chain, mean over histories)", ""] + steps_table(fixed, size)
            rep += ["### Stitched walk-forward path (fixed chain; sum over the test pieces, mean over histories)", ""]
            L, res["stitched"] = stitched(fixed)
            rep += L
            results[str(size)] = res
    (OUT / "report.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    (OUT / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    print(OUT / "report.md")


if __name__ == "__main__":
    main()
