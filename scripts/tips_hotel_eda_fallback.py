import os
import pandas as pd
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages

# Paths
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(ROOT, "tips.csv")
OUTPUTS_DIR = os.path.join(ROOT, "outputs")
pos = os.makedirs(OUTPUTS_DIR, exist_ok=True)
PDF_PATH = os.path.join(OUTPUTS_DIR, "tips_hotel_analysis_fallback.pdf")

# Load
print("Loading data:", DATA_PATH)
df = pd.read_csv(DATA_PATH)
if "tip_pct" not in df.columns:
    df["tip_pct"] = df["tip"] / df["total_bill"] * 100

print(df.describe(include='all'))

# Style
sns.set_style("whitegrid")
sns.set_palette("deep")

with PdfPages(PDF_PATH) as pdf:
    # Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df["total_bill"], bins=35, kde=True)
    plt.title("Total Bill Distribution")
    png_path = os.path.join(OUTPUTS_DIR, "01_total_bill_distribution.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    plt.figure(figsize=(10, 6))
    sns.histplot(df["tip"], bins=30, kde=True, color="orange")
    plt.title("Tip Distribution")
    png_path = os.path.join(OUTPUTS_DIR, "02_tip_distribution.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    plt.figure(figsize=(10, 6))
    sns.violinplot(data=df, y="tip_pct", palette="viridis")
    plt.title("Tip % Distribution")
    png_path = os.path.join(OUTPUTS_DIR, "03_tip_pct_distribution.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    # Composition
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x="day", hue="time")
    plt.title("Transactions by Day and Time")
    png_path = os.path.join(OUTPUTS_DIR, "04_transactions_by_day_time.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x="smoker", hue="sex")
    plt.title("Smoker vs Non-Smoker by Sex")
    png_path = os.path.join(OUTPUTS_DIR, "05_smoker_sex_count.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x="size", color="purple")
    plt.title("Party Size Distribution")
    png_path = os.path.join(OUTPUTS_DIR, "06_party_size_count.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    # Relationship
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x="total_bill", y="tip", hue="time", style="smoker", size="size", sizes=(20, 150))
    plt.title("Tip vs Total Bill")
    png_path = os.path.join(OUTPUTS_DIR, "07_tip_vs_total_bill.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x="total_bill", y="tip_pct", hue="day")
    plt.title("Tip % vs Total Bill by Day")
    png_path = os.path.join(OUTPUTS_DIR, "08_tip_pct_vs_total_bill.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    # Correlation
    corr = df.select_dtypes(include=np.number).corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
    plt.title("Correlation Matrix")
    png_path = os.path.join(OUTPUTS_DIR, "09_corr_matrix.png")
    plt.savefig(png_path, bbox_inches="tight")
    pdf.savefig(); plt.close()

    # Add summary page in text
    fig_text = plt.figure(figsize=(11, 8.5))
    fig_text.clf()
    text = (
        "Data size: {} rows x {} cols\n".format(df.shape[0], df.shape[1]) +
        "Mean tip % by sex:\n" + str(df.groupby('sex')['tip_pct'].mean()) + "\n\n" +
        "Mean tip % by smoker:\n" + str(df.groupby('smoker')['tip_pct'].mean()) + "\n\n" +
        "ANOVA tip % by day (p-value): {:.4f}\n".format(stats.f_oneway(*(df[df.day == d].tip_pct for d in df.day.unique())).pvalue)
    )
    plt.text(0.01, 0.95, text, verticalalignment='top', fontsize=12, family='monospace')
    plt.axis('off')
    pdf.savefig(); plt.close()

print("Fallback PDF created:", PDF_PATH)

# Create an HTML summary with all plots
HTML_PATH = os.path.join(OUTPUTS_DIR, "tips_hotel_analysis_fallback.html")
plot_files = [
    "01_total_bill_distribution.png",
    "02_tip_distribution.png",
    "03_tip_pct_distribution.png",
    "04_transactions_by_day_time.png",
    "05_smoker_sex_count.png",
    "06_party_size_count.png",
    "07_tip_vs_total_bill.png",
    "08_tip_pct_vs_total_bill.png",
    "09_corr_matrix.png",
]

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write("<html><head><meta charset='utf-8'><title>Fallback Hotel EDA HTML Report</title>")
    f.write("<style>body{font-family:Arial,sans-serif;margin:30px;}h1{color:#003366;}img{max-width:100%;height:auto;border:1px solid #ccc;margin-bottom:16px;}</style></head><body>")
    f.write("<h1>Fallback Hotel EDA Report</h1>")
    f.write("<p>All plots were exported to PNG and embedded below.</p>")
    for idx, name in enumerate(plot_files, start=1):
        plot_path = os.path.join(OUTPUTS_DIR, name)
        if os.path.exists(plot_path):
            f.write(f"<h2>{idx}. {name.replace('_', ' ').replace('.png','').title()}</h2>")
            f.write(f"<img src='outputs/{name}' alt='{name}' />")
    f.write("</body></html>")

print("Fallback HTML created:", HTML_PATH)
