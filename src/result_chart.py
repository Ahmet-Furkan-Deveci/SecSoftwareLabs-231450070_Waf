import pandas as pd
import matplotlib
matplotlib.use("Agg")  # grafik penceresi acmadan dosyaya kaydet
import matplotlib.pyplot as plt

from src.compare import metrics

CSV_PATH = "output/comparison.csv"
OUT_PATH = "output/6_sonuc_yuzdeleri.png"


def main():
    # compare.py'nin kaydettigi gercek test sonuclarini okur
    df = pd.read_csv(CSV_PATH)
    table = pd.DataFrame({
        "Imza motoru": metrics(df["label"], df["sig"]),
        "ML (Random Forest)": metrics(df["label"], df["ml"]),
    }) * 100
    print(table.round(1))

    ax = table.plot(kind="bar", rot=0, figsize=(9, 5), width=0.75,
                    color=["#E07B39", "#2F6DB5"])
    ax.set_title("Imza motoru ve ML sonuclari (ayni test verisi)")
    ax.set_ylabel("Yuzde (%)")
    ax.set_ylim(0, 115)
    for bars in ax.containers:
        ax.bar_label(bars, fmt="%%%.1f", padding=3)
    ax.legend(loc="upper right", ncol=2)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT_PATH, dpi=150)
    plt.close(ax.figure)
    print("Grafik kaydedildi:", OUT_PATH)


if __name__ == "__main__":
    main()