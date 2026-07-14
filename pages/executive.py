from dash import html
import dash_bootstrap_components as dbc
import pandas as pd

df = pd.read_csv(
    "data/Diwali Sales Data.csv",
    encoding="latin1"
)

df = df.dropna(subset=["Amount"])

total_sales = int(df["Amount"].sum())
total_orders = int(df["Orders"].sum())
customers = df["User_ID"].nunique()
states = df["State"].nunique()

layout = dbc.Container([

    html.H1("Executive Summary"),

    dbc.Row([

        dbc.Col(
            dbc.Card(
                dbc.CardBody([
                    html.H3(f"₹ {total_sales:,.0f}"),
                    html.P("Total Sales")
                ])
            ), width=3
        ),

        dbc.Col(
            dbc.Card(
                dbc.CardBody([
                    html.H3(f"{total_orders:,}"),
                    html.P("Orders")
                ])
            ), width=3
        ),

        dbc.Col(
            dbc.Card(
                dbc.CardBody([
                    html.H3(customers),
                    html.P("Customers")
                ])
            ), width=3
        ),

        dbc.Col(
            dbc.Card(
                dbc.CardBody([
                    html.H3(states),
                    html.P("States")
                ])
            ), width=3
        ),
    ])
], fluid=True)