import pandas as pd

from scripts.paths import DATA_FILE


def load_retail(path=None):
    p = path or DATA_FILE
    # print("[load_data] reading", p)
    df = pd.read_excel(p)
    return df


if __name__ == "__main__":
    print(load_retail().head())
