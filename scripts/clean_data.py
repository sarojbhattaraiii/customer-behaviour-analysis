import pandas as pd


def clean_transactions(df):
    data = df.copy()
    data = data[data["Description"].notna()]
    data = data[data["CustomerId"].notna()]
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]
    return data
