"""A3 pseudobulk (not yet written). Column names from docs/recon.md live here only."""

COLS = {
    "donor": "individual_id",
    "sample": "sanger_sample_id",
    "state": "condition",
    "label": "label",
    "category": "category",
    "ensembl": "gene_ids",  # in adata.var
}
STATE_ORDER = {"Healthy": 0, "CD_uninflamed": 1, "CD_inflamed": 2}
FOCUS_LABELS = {
    "fibroblast": ["Fibroblasts"],
    "macrophage": ["Macrophages CD163-hi", "Macrophages CD163-lo", "Macrophages ITGA4+",
                   "Macrophages CCL3/4+ CXCL9/10+"],
    "monocyte": ["Monocytes S100A8/9+", "Monocytes SOD2+"],
}
