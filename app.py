from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

app = Dash(
    __name__,
    suppress_callback_exceptions=True,
    external_stylesheets=[dbc.themes.CYBORG]
)

app.title = "Diwali Sales Dashboard"

sidebar = html.Div(
    [
        html.H2("🪔 Diwali Dashboard"),
        html.Hr(),

        dbc.Nav(
            [
                dbc.NavLink("Executive", href="/", active="exact"),
                dbc.NavLink("Sales", href="/sales", active="exact"),
                dbc.NavLink("Customers", href="/customers", active="exact"),
                dbc.NavLink("Products", href="/products", active="exact"),
            ],
            vertical=True,
            pills=True,
        ),
    ],
    className="sidebar"
)

content = html.Div(id="page-content", className="content")

app.layout = html.Div(
    [
        dcc.Location(id="url"),
        sidebar,
        content
    ]
)


@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)
def display_page(pathname):

    if pathname == "/sales":
        from pages.sales import layout
        return layout

    elif pathname == "/customers":
        from pages.customers import layout
        return layout

    elif pathname == "/products":
        from pages.products import layout
        return layout

    else:
        from pages.executive import layout
        return layout

server = app.server

if __name__ == "__main__":
    app.run(debug=True)