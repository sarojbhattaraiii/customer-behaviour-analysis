from scripts.clean_data import clean_transactions, filter_uk
from scripts.cohort_analysis import cohort_table
from scripts.features import customer_order_stats
from scripts.load_data import load_retail
from scripts.paths import OUTPUT_DIR
from scripts.rfm import compute_rfm, rfm_scores
from scripts.viz_helpers import save_top_countries_bar


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    raw = load_retail()
    clean = clean_transactions(raw)
    uk = filter_uk(clean)
    print("done cleaning — rows", len(clean), "uk", len(uk))

    stats = customer_order_stats(clean)
    stats.to_csv(OUTPUT_DIR / "customer_stats.csv", index=False)

    rfm = rfm_scores(compute_rfm(clean))
    rfm.to_csv(OUTPUT_DIR / "rfm_scores.csv", index=False)

    cohort = cohort_table(clean)
    cohort.to_csv(OUTPUT_DIR / "cohort_retention.csv")

    country_rev = clean.groupby("Country")["Revenue"].sum()
    country_rev.to_csv(OUTPUT_DIR / "revenue_by_country.csv")
    try:
        save_top_countries_bar(country_rev, OUTPUT_DIR / "top_countries.png")
    except Exception as e:
        print("chart skipped", e)


if __name__ == "__main__":
    main()
