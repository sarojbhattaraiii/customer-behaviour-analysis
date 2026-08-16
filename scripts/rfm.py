"""RFM helpers — recency frequency monetary."""
import pandas as pd


def compute_rfm(df, ref_date=None):
    if ref_date is None:
        ref_date = df["InvoiceDate"].max()
    snap = df.groupby("CustomerID").agg(
        frequency=("InvoiceNo", "nunique"),
        monetary=("Revenue", "sum"),
        last_purchase=("InvoiceDate", "max"),
    )
    snap["recency_days"] = (ref_date - snap["last_purchase"]).dt.days
    snap["avg_order_value"] = snap["monetary"] / snap["frequency"].replace(0, 0)
    return snap.reset_index()


def rfm_scores(rfm_df):
    r = rfm_df.copy()
    r["R_score"] = pd.qcut(r["recency_days"], 5, labels=[5, 4, 3, 2, 1], duplicates="drop")
    r["F_score"] = pd.qcut(r["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
    r["M_score"] = pd.qcut(r["monetary"], 5, labels=[1, 2, 3, 4, 5], duplicates="drop")
    r["RFM_segment"] = r["R_score"].astype(str) + r["F_score"].astype(str) + r["M_score"].astype(str)
    return r


def segment_summary(rfm_df):
    return rfm_df["RFM_segment"].value_counts().head(20)
