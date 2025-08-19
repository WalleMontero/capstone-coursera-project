"""Aplicación Dash de ejemplo para el proyecto Capstone.

Esta aplicación es solo un bosquejo. Sustituya los datos y callbacks según sus
propios análisis. Para ejecutarla, instale Plotly Dash y ejecute `python
app/dash_app.py`.
"""
import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# Datos de ejemplo: reemplace con sus propios datos
sample_data = pd.DataFrame({
    'Masa': [2000, 4000, 6000, 8000],
    'Éxito': [1, 1, 0, 0],
    'Sitio': ['CCAFS SLC 40', 'KSC LC 39A', 'VAFB SLC 4E', 'CCAFS LC 40']
})

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1('Dashboard Capstone'),
    dcc.Dropdown(
        id='site-dropdown',
        options=[{'label': s, 'value': s} for s in sample_data['Sitio'].unique()],
        value=sample_data['Sitio'].unique()[0],
        clearable=False
    ),
    dcc.Graph(id='scatter-chart')
])

@app.callback(
    dash.Output('scatter-chart', 'figure'),
    dash.Input('site-dropdown', 'value')
)
def update_chart(site):
    df = sample_data[sample_data['Sitio'] == site]
    fig = px.scatter(df, x='Masa', y='Éxito', title=f'Éxitos vs Masa para {site}')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
