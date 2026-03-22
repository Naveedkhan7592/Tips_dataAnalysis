import os
import pandas as pd
import dash
from dash import dcc, html, callback, Output, Input, State, send_bytes
import scipy.stats as stats
import plotly.express as px

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(ROOT, "tips.csv")

# Load data
print("Loading data from", DATA_PATH)
df = pd.read_csv(DATA_PATH)
if "tip_pct" not in df.columns:
    df["tip_pct"] = df["tip"] / df["total_bill"] * 100

app = dash.Dash(__name__, title="Tips Hotel Data Dashboard")

app.layout = html.Div([
    html.H1("Tips / Hospitality Data Interactive Dashboard"),
    html.P("Filter and explore four dimensions: Distribution, Composition, Relationship, Comparison"),

    html.Div([
        html.Div([
            html.Label("Day"),
            dcc.Dropdown(
                id="sel-day",
                options=[{"label": d, "value": d} for d in sorted(df["day"].unique())],
                value=[],  # all
                multi=True,
                placeholder="Select day(s)"
            ),
        ], style={"width": "32%", "display": "inline-block", "margin": "0 1%"}),

        html.Div([
            html.Label("Time"),
            dcc.Dropdown(
                id="sel-time",
                options=[{"label": t, "value": t} for t in sorted(df["time"].unique())],
                value=[],
                multi=True,
                placeholder="Select time(s)"
            )
        ], style={"width": "32%", "display": "inline-block", "margin": "0 1%"}),

        html.Div([
            html.Label("Smoker"),
            dcc.Dropdown(
                id="sel-smoker",
                options=[{"label": s, "value": s} for s in sorted(df["smoker"].unique())],
                value=[],
                multi=True,
                placeholder="Select smoker status"
            )
        ], style={"width": "32%", "display": "inline-block", "margin": "0 1%"}),
    ]),

    html.Hr(),

    html.Button("Download PDF report (current filters)", id="btn-download-pdf", n_clicks=0, style={"marginBottom": "12px"}),
    dcc.Download(id="download-pdf"),
    html.Div(id="pdf-status", style={"marginBottom": "20px", "color": "green"}),

    html.Div([
        dcc.Graph(id="hist-total-bill"),
        dcc.Graph(id="hist-tip"),
    ], style={"display": "flex", "flexWrap": "wrap"}),

    html.Div([
        dcc.Graph(id="violin-tip-pct"),
        dcc.Graph(id="corr-matrix"),
    ], style={"display": "flex", "flexWrap": "wrap"}),

    html.Div([
        dcc.Graph(id="scatter-tip-bill"),
        dcc.Graph(id="scatter-tip-pct-bill")
    ], style={"display": "flex", "flexWrap": "wrap"}),

    html.Div([
        dcc.Graph(id="bar-sex"),
        dcc.Graph(id="bar-smoker"),
        dcc.Graph(id="bar-day")
    ], style={"display": "flex", "flexWrap": "wrap"}),

    html.H2("Statistical Summary"),
    html.Div(id="stat-summary", style={"whiteSpace": "pre-wrap", "fontFamily": "monospace"}),

], style={"padding": "10px 30px"})


def filter_df(day, time, smoker):
    dff = df.copy()
    if day:
        dff = dff[dff["day"].isin(day)]
    if time:
        dff = dff[dff["time"].isin(time)]
    if smoker:
        dff = dff[dff["smoker"].isin(smoker)]
    return dff


@callback(
    Output("hist-total-bill", "figure"),
    Output("hist-tip", "figure"),
    Output("violin-tip-pct", "figure"),
    Output("corr-matrix", "figure"),
    Output("scatter-tip-bill", "figure"),
    Output("scatter-tip-pct-bill", "figure"),
    Output("bar-sex", "figure"),
    Output("bar-smoker", "figure"),
    Output("bar-day", "figure"),
    Output("stat-summary", "children"),
    Input("sel-day", "value"),
    Input("sel-time", "value"),
    Input("sel-smoker", "value"),
)
def update_all(day, time, smoker):
    dff = filter_df(day, time, smoker)

    hist_bill = px.histogram(dff, x="total_bill", nbins=30, title="Total Bill Distribution", color_discrete_sequence=["#0072B2"])
    hist_tip = px.histogram(dff, x="tip", nbins=25, title="Tip Distribution", color_discrete_sequence=["#D55E00"])
    violin_tip_pct = px.violin(dff, y="tip_pct", box=True, points="all", title="Tip % Distribution", color_discrete_sequence=["#009E73"])

    corr = dff.select_dtypes(include=["number"]).corr()
    corr_fig = px.imshow(corr, text_auto=True, title="Numeric Correlation Matrix", color_continuous_scale='RdBu', zmin=-1, zmax=1)

    scatter_bill = px.scatter(dff, x="total_bill", y="tip", color="time", symbol="smoker", size="size", title="Tip vs Total Bill", hover_data=["day", "sex"])
    scatter_tip_pct = px.scatter(dff, x="total_bill", y="tip_pct", color="day", trendline="ols", title="Tip % vs Total Bill (by Day)")

    bar_sex = px.bar(dff.groupby("sex")["tip_pct"].mean().reset_index(), x="sex", y="tip_pct", title="Mean Tip % by Sex", color="sex", color_discrete_sequence=["#CC79A7", "#56B4E9"])
    bar_smoker = px.bar(dff.groupby("smoker")["tip_pct"].mean().reset_index(), x="smoker", y="tip_pct", title="Mean Tip % by Smoker", color="smoker", color_discrete_sequence=["#F0E442", "#0072B2"])
    bar_day = px.bar(dff.groupby("day")["tip_pct"].mean().reset_index().sort_values("day"), x="day", y="tip_pct", title="Mean Tip % by Day", color="day")

    # Stats
    male = dff[dff.sex == "Male"]["tip_pct"]
    female = dff[dff.sex == "Female"]["tip_pct"]
    smoker_yes = dff[dff.smoker == "Yes"]["tip_pct"]
    smoker_no = dff[dff.smoker == "No"]["tip_pct"]

    t_mf = stats.ttest_ind(male, female, equal_var=False) if len(male) > 1 and len(female) > 1 else None
    t_sm = stats.ttest_ind(smoker_yes, smoker_no, equal_var=False) if len(smoker_yes) > 1 and len(smoker_no) > 1 else None
    day_groups = [dff[dff.day == d].tip_pct for d in sorted(dff.day.unique()) if len(dff[dff.day == d]) > 1]
    anova_day = stats.f_oneway(*day_groups) if len(day_groups) > 1 else None

    summary = (
        f"Observations: {len(dff)}\n"
        f"Mean total_bill: {dff.total_bill.mean():.2f}, tip: {dff.tip.mean():.2f}, tip_pct: {dff.tip_pct.mean():.2f}\n"
        f"Male vs Female tip_pct t-test: {t_mf}\n"
        f"Smoker vs Non-Smoker tip_pct t-test: {t_sm}\n"
        f"Day ANOVA tip_pct: {anova_day}\n"
    )

    return hist_bill, hist_tip, violin_tip_pct, corr_fig, scatter_bill, scatter_tip_pct, bar_sex, bar_smoker, bar_day, summary


@callback(
    Output("download-pdf", "data"),
    Output("pdf-status", "children"),
    Input("btn-download-pdf", "n_clicks"),
    State("sel-day", "value"),
    State("sel-time", "value"),
    State("sel-smoker", "value"),
)
def download_pdf(n_clicks, day, time, smoker):
    if not n_clicks:
        return None, ""

    dff = filter_df(day, time, smoker)
    summary_text = (
        f"Observations: {len(dff)}\n"
        f"Mean total_bill: {dff.total_bill.mean():.2f}, tip: {dff.tip.mean():.2f}, tip_pct: {dff.tip_pct.mean():.2f}\n"
    )

    html_report = f"""
<html><head><meta charset='utf-8'><style>body{{font-family:Arial,sans-serif;}} h1{{color:#0072B2;}}</style></head><body>
<h1>Tips Hotel Data PDF Report</h1>
<p>Filters: day={day or 'all'}, time={time or 'all'}, smoker={smoker or 'all'}</p>
<pre>{summary_text}</pre>
<h2>Sample Records</h2>
{dff.head(10).to_html(index=False)}
</body></html>
"""

    try:
        from weasyprint import HTML
    except ImportError:
        return None, "Please install weasyprint (pip install weasyprint) to enable PDF export."

    pdf_bytes = HTML(string=html_report).write_pdf()

    def write_pdf(f):
        f.write(pdf_bytes)

    return send_bytes(write_pdf, "tips_hotel_dashboard.pdf"), "PDF ready to download"


if __name__ == "__main__":
    app.run_server(debug=True)
