from dash import html, dcc
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

df = pd.read_csv(
    "data/Diwali Sales Data.csv",
    encoding="latin1"
)

df = df.dropna(subset=["Amount"])

state_sales = (
    df.groupby("State")["Amount"]
    .sum()
    .reset_index()
    .sort_values("Amount", ascending=False)
)

fig1 = px.bar(
    state_sales.head(10),
    x="State",
    y="Amount",
    title="Top States by Sales"
)

gender_fig = px.pie(
    df,
    names="Gender",
    values="Amount",
    title="Sales by Gender"
)

layout = dbc.Container([

    html.H2("Sales Analysis"),

    dbc.Row([
        dbc.Col(dcc.Graph(figure=fig1), width=6),
        dbc.Col(dcc.Graph(figure=gender_fig), width=6)
    ])

], fluid=True)