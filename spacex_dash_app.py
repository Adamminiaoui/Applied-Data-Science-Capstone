"""Interactive SpaceX launch analysis dashboard built with Plotly Dash."""
from __future__ import annotations

from pathlib import Path
from typing import List

import dash
from dash import Dash, Input, Output, dcc, html
import pandas as pd
import plotly.express as px


DATA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "cf-courses-data/CognitiveClass/DA0101EN/projects/spacex_launch_dash.csv"
)
DATA_PATH = Path(__file__).with_name("spacex_launch_dash.csv")


def load_launch_data(local_path: Path, remote_url: str) -> pd.DataFrame:
    """Load the SpaceX launch dataset, downloading it when necessary."""
    if local_path.exists():
        return pd.read_csv(local_path)

    df_remote = pd.read_csv(remote_url)
    df_remote.to_csv(local_path, index=False)
    return df_remote


def _build_metric_card(title: str, value: str) -> html.Div:
    """Create a styled metric card for headline KPIs."""
    return html.Div(
        style={
            "flex": "1 1 200px",
            "minWidth": "180px",
            "background": "linear-gradient(145deg, #eef2ff 0%, #ffffff 100%)",
            "borderRadius": "14px",
            "padding": "18px 20px",
            "boxShadow": "inset 0 1px 0 rgba(255,255,255,0.6), 0 10px 20px rgba(79, 70, 229, 0.12)",
            "border": "1px solid rgba(99, 102, 241, 0.12)",
        },
        children=[
            html.Div(
                title,
                style={
                    "fontSize": "13px",
                    "textTransform": "uppercase",
                    "letterSpacing": "0.07em",
                    "color": "#4c1d95",
                    "marginBottom": "8px",
                    "fontWeight": "600",
                },
            ),
            html.Div(
                value,
                style={
                    "fontSize": "26px",
                    "fontWeight": "700",
                    "color": "#111827",
                },
            ),
        ],
    )


def build_app(data: pd.DataFrame) -> Dash:
    """Create and configure the Dash application."""
    app = dash.Dash(
        __name__,
        title="SpaceX Launch Insights",
        external_stylesheets=[
            "https://cdn.jsdelivr.net/npm/bootswatch@5.3.3/dist/lux/bootstrap.min.css"
        ],
    )

    launch_sites: List[str] = sorted(data["Launch Site"].unique())
    dropdown_options = (
        [{"label": "All Sites", "value": "ALL"}]
        + [{"label": site, "value": site} for site in launch_sites]
    )

    min_payload = data["Payload Mass (kg)"].min()
    max_payload = data["Payload Mass (kg)"].max()
    total_launches = int(len(data))
    successful_launches = int(data["class"].sum())
    success_rate = round(data["class"].mean() * 100, 1)

    app.layout = html.Div(
        style={
            "minHeight": "100vh",
            "background": "linear-gradient(120deg, #0b1026 0%, #1f2a44 100%)",
            "padding": "48px 16px",
        },
        children=[
            html.Div(
                style={"maxWidth": "1180px", "margin": "0 auto"},
                children=[
                    html.Div(
                        style={
                            "backgroundColor": "rgba(255, 255, 255, 0.93)",
                            "borderRadius": "18px",
                            "padding": "36px 32px",
                            "boxShadow": "0 18px 45px rgba(15, 23, 42, 0.25)",
                            "backdropFilter": "blur(6px)",
                        },
                        children=[
                            html.Div(
                                children=[
                                    html.H1(
                                        "SpaceX Launch Insights",
                                        style={
                                            "textAlign": "left",
                                            "color": "#1f2937",
                                            "marginBottom": "6px",
                                        },
                                    ),
                                    html.P(
                                        "Interactive mission analytics covering launch performance by site, payload, and booster variant.",
                                        style={
                                            "color": "#4b5563",
                                            "fontSize": "16px",
                                            "marginBottom": "28px",
                                        },
                                    ),
                                ]
                            ),
                            html.Div(
                                style={
                                    "display": "flex",
                                    "flexWrap": "wrap",
                                    "gap": "16px",
                                    "marginBottom": "32px",
                                },
                                children=[
                                    _build_metric_card("Total Launches", f"{total_launches:,}"),
                                    _build_metric_card("Successful Launches", f"{successful_launches:,}"),
                                    _build_metric_card("Mission Success Rate", f"{success_rate}%"),
                                ],
                            ),
                            html.Div(
                                style={
                                    "display": "flex",
                                    "flexWrap": "wrap",
                                    "gap": "16px",
                                    "alignItems": "stretch",
                                    "marginBottom": "32px",
                                },
                                children=[
                                    html.Div(
                                        style={
                                            "flex": "1 1 260px",
                                            "minWidth": "240px",
                                        },
                                        children=[
                                            html.Label(
                                                "Launch Site",
                                                style={
                                                    "fontWeight": "600",
                                                    "color": "#111827",
                                                    "marginBottom": "8px",
                                                },
                                            ),
                                            dcc.Dropdown(
                                                id="site-dropdown",
                                                options=dropdown_options,
                                                value="ALL",
                                                placeholder="Select a launch site",
                                                clearable=False,
                                                style={"borderRadius": "10px"},
                                            ),
                                        ],
                                    ),
                                    html.Div(
                                        style={
                                            "flex": "2 1 360px",
                                            "minWidth": "280px",
                                            "display": "flex",
                                            "flexDirection": "column",
                                            "justifyContent": "center",
                                        },
                                        children=[
                                            html.Label(
                                                "Payload Mass (kg)",
                                                style={
                                                    "fontWeight": "600",
                                                    "color": "#111827",
                                                    "marginBottom": "12px",
                                                },
                                            ),
                                            dcc.RangeSlider(
                                                id="payload-slider",
                                                min=min_payload,
                                                max=max_payload,
                                                step=100,
                                                value=[min_payload, max_payload],
                                                marks={
                                                    int(min_payload): str(int(min_payload)),
                                                    int(max_payload): str(int(max_payload)),
                                                },
                                                tooltip={"placement": "bottom", "always_visible": True},
                                            ),
                                        ],
                                    ),
                                ],
                            ),
                            html.Div(
                                style={
                                    "display": "flex",
                                    "flexWrap": "wrap",
                                    "gap": "24px",
                                },
                                children=[
                                    html.Div(
                                        style={
                                            "flex": "1 1 420px",
                                            "minWidth": "320px",
                                            "backgroundColor": "#ffffff",
                                            "borderRadius": "16px",
                                            "padding": "12px",
                                            "boxShadow": "0 10px 24px rgba(15, 23, 42, 0.08)",
                                        },
                                        children=[dcc.Graph(id="success-pie-chart")],
                                    ),
                                    html.Div(
                                        style={
                                            "flex": "1 1 420px",
                                            "minWidth": "320px",
                                            "backgroundColor": "#ffffff",
                                            "borderRadius": "16px",
                                            "padding": "12px",
                                            "boxShadow": "0 10px 24px rgba(15, 23, 42, 0.08)",
                                        },
                                        children=[dcc.Graph(id="success-payload-scatter")],
                                    ),
                                ],
                            ),
                        ],
                    ),
                ],
            ),
        ],
    )

    @app.callback(
        Output("success-pie-chart", "figure"),
        Input("site-dropdown", "value"),
    )
    def update_pie_chart(selected_site: str):
        if selected_site == "ALL":
            aggregated = (
                data[data["class"] == 1][["Launch Site", "class"]]
                .groupby("Launch Site")
                .count()
                .reset_index()
            )
            fig = px.pie(
                aggregated,
                names="Launch Site",
                values="class",
                title="Total Successful Launches by Site",
                color_discrete_sequence=px.colors.sequential.Teal,
            )
        else:
            filtered = data[data["Launch Site"] == selected_site]
            counts = filtered["class"].value_counts().rename_axis("Outcome").reset_index(name="Count")
            counts["Outcome"] = counts["Outcome"].map({1: "Success", 0: "Failure"})
            fig = px.pie(
                counts,
                names="Outcome",
                values="Count",
                title=f"Launch Outcomes for {selected_site}",
                color_discrete_sequence=["#199473", "#ef4444"],
            )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(line=dict(color="#ffffff", width=1)),
        )
        fig.update_layout(
            template="plotly_white",
            margin=dict(t=70, l=40, r=40, b=40),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            title_font=dict(size=20, color="#111827"),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                x=0.5,
                xanchor="center",
                font=dict(size=12, color="#111827"),
            ),
        )
        return fig

    @app.callback(
        Output("success-payload-scatter", "figure"),
        Input("site-dropdown", "value"),
        Input("payload-slider", "value"),
    )
    def update_scatter(selected_site: str, payload_range: List[float]):
        low, high = payload_range
        mask = (data["Payload Mass (kg)"] >= low) & (data["Payload Mass (kg)"] <= high)
        filtered = data.loc[mask]

        if selected_site != "ALL":
            filtered = filtered[filtered["Launch Site"] == selected_site]

        fig = px.scatter(
            filtered,
            x="Payload Mass (kg)",
            y="class",
            color="Booster Version Category",
            title=(
                "Payload vs. Outcome for All Sites"
                if selected_site == "ALL"
                else f"Payload vs. Outcome for {selected_site}"
            ),
            labels={"class": "Launch Outcome"},
            color_discrete_sequence=px.colors.qualitative.Safe,
        )
        fig.update_traces(
            marker=dict(size=11, opacity=0.85, line=dict(width=0.5, color="#1f2937"))
        )
        fig.update_yaxes(
            tickmode="array",
            tickvals=[0, 1],
            ticktext=["Failure", "Success"],
            title=None,
        )
        fig.update_xaxes(title="Payload Mass (kg)", showgrid=True, gridcolor="#e5e7eb")
        fig.update_layout(
            template="plotly_white",
            margin=dict(t=70, l=40, r=40, b=40),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            title_font=dict(size=20, color="#111827"),
            legend=dict(
                title="Booster Version", orientation="h", yanchor="bottom", y=-0.25, x=0.5, xanchor="center"
            ),
        )
        return fig

    return app


def main() -> None:
    dataframe = load_launch_data(DATA_PATH, DATA_URL)
    app = build_app(dataframe)
    app.run(debug=False)


if __name__ == "__main__":
    main()
