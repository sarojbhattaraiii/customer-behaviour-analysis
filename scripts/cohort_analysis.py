"""basic cohort pivot."""
import pandas as pd


def cohort_table(df):
    d = df.copy()
    d["cohort_month"] = d.groupby("CustomerID")["InvoiceDate"].transform("min").dt.to_period("M")
    d["order_month"] = d["InvoiceDate"].dt.to_period("M")
    ct = (
        d.groupby(["cohort_month", "order_month"])
        .agg(customers=("CustomerID", "nunique"))
        .reset_index()
    )
    ct["period_number"] = (ct["order_month"] - ct["cohort_month"]).apply(lambda x: x.n)
    pivot = ct.pivot(index="cohort_month", columns="period_number", values="customers")
    return pivot


def cohort_retention_rates(pivot):
    return pivot.div(pivot.iloc[:, 0], axis=0)
