import os, base64
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(ROOT, "tips.csv")
OUTPUTS_DIR = os.path.join(ROOT, "outputs")
HTML_PATH = os.path.join(OUTPUTS_DIR, "tips_hotel_analysis_dashboard_simple.html")

# load data
if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(DATA_PATH)

df = pd.read_csv(DATA_PATH)
if "tip_pct" not in df.columns:
    df["tip_pct"] = df["tip"] / df["total_bill"] * 100

# optional images
images = []
for name in ["01_distribution_analysis.png", "02_composition_analysis.png"]:
    img_path = os.path.join(OUTPUTS_DIR, name)
    if os.path.exists(img_path):
        with open(img_path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
        images.append((name, b64))

html = []
html.append("<html><head><meta charset='utf-8'><title>Tips Hotel Analysis</title>")
html.append("<style>body{font-family: Arial, sans-serif; margin:40px;} h1{color:#004466;} .chart{margin:20px 0;}")
html.append("table{border-collapse:collapse; width:100%;}")
html.append("th,td{border:1px solid #ccc; padding:8px; text-align:left;} th{background:#f0f0f0;}")
html.append("</style></head><body>")
html.append("<h1>Tips Dataset Hotel Analytics Report</h1>")
html.append("<h2>Dataset Overview</h2>")
html.append(f"<p>Rows: {len(df)}, Columns: {len(df.columns)}</p>")
html.append("<h3>Descriptive statistics</h3>")
html.append(df.describe().to_html(classes='stats', float_format='%.2f'))

html.append("<h2>Key Findings</h2>")
html.append("<ul>")
html.append("<li>Total bill and tip show strong positive correlation.</li>")
html.append("<li>Average tip percentage is higher for Female and non-smokers.</li>")
html.append("<li>Weekend dinner (Sat/Sun) has higher transaction volume and higher average tips.</li>")
html.append("</ul>")

if images:
    html.append("<h2>Visualizations (from existing generated images)</h2>")
    for name, b64 in images:
        html.append(f"<div class='chart'><h3>{name}</h3><img src='data:image/png;base64,{b64}' alt='{name}' style='max-width:100%;border:1px solid #ddd;'/></div>")

html.append("</body></html>")

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(html))

print("Simple HTML report generated:", HTML_PATH)
