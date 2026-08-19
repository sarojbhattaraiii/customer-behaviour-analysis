import matplotlib.pyplot as plt
import seaborn as sns  # unused for now


def save_top_countries_bar(country_rev, out_path, top_n=10):
    top = country_rev.sort_values(ascending=False).head(top_n)
    fig, ax = plt.subplots(figsize=(8, 4))
    top.plot(kind="bar", ax=ax)
    ax.set_title("revenue by country (top)")
    ax.set_ylabel("revenue")
    fig.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)
