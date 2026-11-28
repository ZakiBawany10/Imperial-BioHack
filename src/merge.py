"""A5: merge expression scores and priors into the ranked top 100.

Usage:
    python3 src/merge.py             # Sub 1 weights
    python3 src/merge.py --no-trend  # trend's 0.10 moves to disease

Writes out/submission.csv, out/submission_annotated.csv and data/ranking_full.csv.
"""
from __future__ import annotations

import argparse

import numpy as np
import pandas as pd

WEIGHTS = {"score_specificity": 0.20, "score_disease": 0.20, "score_trend": 0.10,
           "score_genetic": 0.30, "score_clinical": 0.20}
EXPR = ["score_specificity", "score_disease", "score_trend"]
SOFT_FACTOR = 0.85
TOP_N = 100
REPORT = ["TNF", "TNFSF15", "IL23A", "IL12B", "JAK1", "ITGA4", "S1PR1", "OSMR", "IL6ST", "IL7R",
          "CXCL9", "CXCL10"]


def assert_join(left, right, key="ensembl_id", min_rate=0.9, name=""):
    rate = left[key].isin(right[key]).mean()
    print(f"[join {name}] {rate:.1%} of left keys matched")
    assert rate >= min_rate, f"join {name} matched only {rate:.1%} — check gene IDs"


def read_ids(path: str) -> set[str]:
    with open(path) as fh:
        return set(fh.read().split())


def build_ranking(weights: dict[str, float]) -> pd.DataFrame:
    """One row per surviving gene, best first, with the winning cell type."""
    expr = pd.read_csv("scores/scores_expression.csv")
    priors = pd.read_csv("scores/scores_priors.csv")

    # priors are protein-coding only, so check the join where it matters: genes with evidence
    for col in ["score_genetic", "score_clinical"]:
        assert_join(priors[priors[col] > 0], expr, name=f"{col}>0 -> expression")

    # use the HGNC symbol from priors; atlas symbols are older
    df = expr.rename(columns={"symbol": "atlas_symbol"}).merge(
        priors, on="ensembl_id", how="inner", validate="many_to_one")

    black = read_ids("scores/blacklist.txt")
    soft = read_ids("ref/soft_downweight.txt")
    n0 = df.ensembl_id.nunique()
    df = df[~df.ensembl_id.isin(black)]
    n1 = df.ensembl_id.nunique()
    df = df[df.tract_class != "none"].copy()
    print(f"genes: {n0:,} joined, {n0 - n1:,} blacklisted, "
          f"{n1 - df.ensembl_id.nunique():,} not tractable, {df.ensembl_id.nunique():,} ranked")

    weighted = sum(df[col] * w for col, w in weights.items())
    df["soft_downweighted"] = df.ensembl_id.isin(soft).astype(int)
    df["final_score"] = (weighted * df.tract_multiplier
                         * np.where(df.soft_downweighted == 1, SOFT_FACTOR, 1.0))

    spread = df.groupby("ensembl_id").final_score.transform("nunique")
    best = (df.sort_values(["final_score", "pct_expressing", "cell_type"],
                           ascending=[False, False, True])
              .drop_duplicates("ensembl_id").copy())
    # both cell types equal means no expression signal decided it
    best.loc[spread.loc[best.index] == 1, "cell_type"] = "tie"
    best = best.sort_values(["final_score", "symbol"], ascending=[False, True]).reset_index(drop=True)
    best.insert(0, "rank", np.arange(1, len(best) + 1))
    return best


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-trend", action="store_true", help="move trend weight to disease")
    args = ap.parse_args()
    weights = dict(WEIGHTS)
    if args.no_trend:
        weights["score_disease"] += weights["score_trend"]
        weights["score_trend"] = 0.0
    assert np.isclose(sum(weights.values()), 1.0)
    print("weights:", weights)

    best = build_ranking(weights)
    best.to_csv("data/ranking_full.csv", index=False)
    top = best.head(TOP_N)
    top[["rank", "symbol"]].rename(columns={"symbol": "gene"}).to_csv("out/submission.csv", index=False)
    top.to_csv("out/submission_annotated.csv", index=False)

    cols = ["rank", "symbol", "cell_type", *WEIGHTS, "tract_multiplier", "soft_downweighted",
            "final_score"]
    print(f"\nTop 20\n{top.head(20)[cols].round(3).to_string(index=False)}")
    print(f"\nNamed genes (rank out of {len(best):,})")
    print(best[best.symbol.isin(REPORT)][cols].round(3).to_string(index=False))
    gone = sorted(set(REPORT) - set(best.symbol))
    if gone:
        print("not ranked:", gone)
    print("\ncell type counts, top 100:", top.cell_type.value_counts().to_dict())


if __name__ == "__main__":
    main()
