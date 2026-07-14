from dash import html, dcc
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc

df = pd.read_csv(
    "data/Diwali Sales Data.csv",
    encoding="latin1"
)

df = df.dropna(subset=["Amount"])

fig = px.bar(
    df.groupby("Age Group")["Amount"]
    .sum()
    .reset_index(),
    x="Age Group",
    y="Amount",
    title="Sales by Age Group"
)

layout = dbc.Container([

    html.H2("Customer Analysis"),

    dcc.Graph(figure=fig)

], fluid=True)