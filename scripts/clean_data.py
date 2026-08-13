import pandas as pd


def clean_transactions(df):
    data = df.copy()
    data = data[data["Description"].notna()]
    data = data[data["CustomerID"].notna()]
    data = data[~data["InvoiceNo"].astype(str).str.startswith("C")]
    data = data[(data["Quantity"] > 0) & (data["UnitPrice"] > 0)]
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]
    data = data.reset_index(drop=True)
    return data


def filter_uk(df):
    return df[df["Country"] == "United Kingdom"]
