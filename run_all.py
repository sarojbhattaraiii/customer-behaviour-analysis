from scripts.clean_data import clean_transactions
from scripts.load_data import load_retail


def main():
    raw = load_retail()
    clean = clean_transactions(raw)
    print("rows after clean", len(clean))


if __name__ == "__main__":
    main()
