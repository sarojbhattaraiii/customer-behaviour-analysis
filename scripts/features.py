import pandas as pd


def customer_order_stats(df):
    g = (
        df.groupby("CustomerID")
        .agg(
            order_count=("InvoiceNo", "nunique"),
            total_revenue=("Revenue", "sum"),
            last_order=("InvoiceDate", "max"),
            first_order=("InvoiceDate", "min"),
        )
        .reset_index()
    )
    return g


def revenue_by_country(df):
    return df.groupby("Country")["Revenue"].sum()
