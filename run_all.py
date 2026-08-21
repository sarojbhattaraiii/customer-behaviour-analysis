from scripts.clean_data import clean_transactions
from scripts.features import customer_order_stats
from scripts.load_data import load_retail
from scripts.paths import OUTPUT_DIR
from scripts.rfm import compute_rfm, rfm_scores


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    raw = load_retail()
    clean = clean_transactions(raw)
    stats = customer_order_stats(clean)
    stats.to_csv(OUTPUT_DIR / "customer_stats.csv", index=False)
    rfm = rfm_scores(compute_rfm(clean))
    rfm.to_csv(OUTPUT_DIR / "rfm_scores.csv", index=False)


if __name__ == "__main__":
    main()

# logging todo
