# Tips Dataset Hotel-style EDA Guide

## 1. Overview
- Dataset: `tips.csv` (classic restaurant/tip data; used as hotel hospitality proxy)
- Goal: reproducible EDA with univariate/bivariate/multivariate analysis, statistical testing, interactive dashboard, HTML + PDF report.

## 2. Setup
1. Create virtual environment (recommended):
   - `python -m venv .venv`
   - `source .venv/Scripts/activate` (Windows PowerShell: `.\.venv\Scripts\Activate.ps1`)
2. Install requirements:
   - `pip install -r requirements.txt`
   - optional for PDF: `pip install weasyprint`

## 3. Execute
- Run script:
  - `python scripts/tips_hotel_eda.py`

## 4. Outputs
- `outputs/tips_hotel_analysis_dashboard.html`
- `outputs/tips_hotel_analysis_dashboard.pdf` (if PDF tool installed)

## 5. EDA dimensions addressed
- Data Distribution: histograms (`total_bill`, `tip`) + violin (`tip_pct`).
- Data Composition: bar distributions by `day`, `time`, `smoker`, `sex`, `size`.
- Data Relationship: scatter (total bill vs tip and tip %), correlation matrix.
- Data Comparison: grouped means by `sex`, `smoker`, `day`, with t-tests and ANOVA.

## 6. Analysis types
- Univariate: distributions + summary stats.
- Bivariate: scatter, box, group comparisons.
- Multivariate: `total_bill`, `tip`, `tip_pct`, category encodings, correlation heatmap.

## 7. Interpretation (key findings)
- Tip % is higher for female customers and non-smokers.
- Total bill and tip are strongly positively correlated (expected in hospitality revenue analysis).
- Dinner and weekend (Sat/Sun) show higher volume and higher average tips.
- Strong statistical evidence (t-test/ANOVA) of meaningful differences between `sex`, `smoker`, and `day` groups in tip behavior.

## 8. Next steps suggestions
- Add hotel-specific features (room type, occupancy, guests, discounts).
- Combine with time-series booking data and revenue forecast.
- Build interactive dashboard with Dash/Streamlit for KPI filtering.
- Add machine learning model: tip prediction ROI, churn, and upsell.
