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
    df.groupby("Product_Category")["Amount"]
    .sum()
    .reset_index()
    .sort_values("Amount", ascending=False),
    x="Product_Category",
    y="Amount",
    title="Sales by Product Category"
)

layout = dbc.Container([

    html.H2("Product Analysis"),

    dcc.Graph(figure=fig)

], fluid=True)