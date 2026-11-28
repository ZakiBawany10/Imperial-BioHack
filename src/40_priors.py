"""Packet B — priors: genetics (B2), TWAS (B3), clinical (B4), tractability (B5), blacklist (B6).

Run from repo root:  python src/40_priors.py
Every external pull is cached to data/ on first success; re-runs read the cache.

NOTE: Open Targets now uses MONDO IDs. The packet's EFO IDs return null:
  Crohn's  EFO_0000384 -> MONDO_0005011
  IBD      EFO_0003767 -> MONDO_0005265
  UC       EFO_0000729 -> MONDO_0005101
"""
import json
import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA, REF, SCORES = ROOT / "data", ROOT / "ref", ROOT / "scores"
OT_URL = "https://api.platform.opentargets.org/api/v4/graphql"

DISEASES = {"CD": "MONDO_0005011", "IBD": "MONDO_0005265", "UC": "MONDO_0005101"}


def ot_query(query, variables, retries=4):
    for i in range(retries):
        try:
            r = requests.post(OT_URL, json={"query": query, "variables": variables}, timeout=120)
            r.raise_for_status()
            out = r.json()
            if "errors" in out:
                raise RuntimeError(out["errors"])
            return out["data"]
        except Exception as e:  # noqa: BLE001
            if i == retries - 1:
                raise
            print(f"  retry {i + 1}: {e}")
            time.sleep(2 * (i + 1))


def rank_normalise_nonzero(s):
    """Non-zero values -> rank/n_nonzero on (0,1]; zeros stay 0. Never mid-rank missing."""
    s = s.fillna(0).astype(float)
    out = pd.Series(0.0, index=s.index)
    nz = s > 0
    if nz.any():
        out[nz] = s[nz].rank(method="average") / nz.sum()
    return out


# ---------------------------------------------------------------- B2 genetics
ASSOC_Q = """
query($efo:String!, $idx:Int!, $size:Int!) {
  disease(efoId:$efo) {
    id name
    associatedTargets(enableIndirect:false, page:{index:$idx, size:$size}) {
      count
      rows { target { id approvedSymbol }
             datatypeScores { id score }
             datasourceScores { id score } }
    }
  }
}"""


def pull_associations(efo, size=500):
    cache = DATA / f"opentargets_assoc_{efo}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    rows, idx = [], 0
    while True:
        d = ot_query(ASSOC_Q, {"efo": efo, "idx": idx, "size": size})["disease"]
        at = d["associatedTargets"]
        rows += at["rows"]
        print(f"  {efo}: {len(rows)}/{at['count']}")
        if len(rows) >= at["count"] or not at["rows"]:
            break
        idx += 1
    assert len(rows) == at["count"], f"{efo}: got {len(rows)} of {at['count']}"
    cache.write_text(json.dumps(rows))
    return rows


def genetics_table():
    frames = []
    for tag, efo in DISEASES.items():
        rows = pull_associations(efo)
        recs = []
        for r in rows:
            dt = {x["id"]: x["score"] for x in r["datatypeScores"]}
            ds = {x["id"]: x["score"] for x in r["datasourceScores"]}
            recs.append({"ensembl_id": r["target"]["id"],
                         "symbol": r["target"]["approvedSymbol"],
                         f"gen_{tag}": dt.get("genetic_association", 0.0),
                         f"l2g_{tag}": ds.get("gwas_credible_sets", 0.0)})
        df = pd.DataFrame(recs)
        print(f"[{tag}] {len(df)} direct assoc, {(df[f'gen_{tag}'] > 0).sum()} with genetic evidence")
        frames.append(df)
    g = frames[0]
    for f in frames[1:]:
        g = g.merge(f, on=["ensembl_id", "symbol"], how="outer")
    cols = [f"{p}_{t}" for t in ("IBD", "CD", "UC") for p in ("gen", "l2g")]
    g[cols] = g[cols].fillna(0.0)
    return g


if __name__ == "__main__":
    gen = genetics_table()
    gen.to_csv(DATA / "genetics_raw.csv", index=False)
    print(gen.sort_values("gen_CD", ascending=False).head(15).to_string(index=False))
