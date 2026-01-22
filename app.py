import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.graph_objects as go
from simulation import Tank, PIDController, Simulation
from plots import wykres_wysokosci, wykres_doplywu, wykres_uchybu

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Symulacja zbiornika cieczy z regulatorem"),
    html.Div([
        html.Label("Początkowa wysokość cieczy (m):"),
        dcc.Input(id='initial-height', type='number', value=0),
    ]),
    html.Div([
        html.Label("Wysokość docelowa (m):"),
        dcc.Input(id='set-point', type='number', value=5.0),
    ]),
    html.Div([
        html.Label("Długość zbiornika (m):"),
        dcc.Input(id='tank-length', type='number', value=5),
        html.Label("Szerokość zbiornika (m):"),
        dcc.Input(id='tank-width', type='number', value=5),
    ]),
    html.Label("Rodzaj regulatora:"),
    dcc.Dropdown(id='regulator-selector',
                 options=[{'label': 'PI', 'value':'PI'},
                          {'label': 'PD', 'value':'PD'},
                          {'label': 'PID', 'value':'PID'}],
                 value='PID'),
    html.Div([
        html.Label("Kp:"), dcc.Input(id='Kp', type='number', value=2.0),
        html.Label("Ki:"), dcc.Input(id='Ki', type='number', value=0.1),
        html.Label("Kd:"), dcc.Input(id='Kd', type='number', value=0.01),
    ]),
    html.Div([
        html.Label("Czas symulacji (s):"),
        dcc.Input(id='simulation-time', type='number', value=100),
    ]),
    dcc.Checklist(id='anti-windup-checkbox', options=[{'label':'Anty-windup','value':'anti-windup'}], value=[]),
    dcc.Graph(id='output-plot'),
    html.Div([
        dcc.Graph(id='inflow-plot', style={'display':'inline-block', 'width':'48%'}),
        dcc.Graph(id='error-plot', style={'display':'inline-block', 'width':'48%'}),
    ])
])

@app.callback(
    [Output('output-plot','figure'),
     Output('inflow-plot','figure'),
     Output('error-plot','figure')],
    [Input('initial-height','value'),
     Input('set-point','value'),
     Input('simulation-time','value'),
     Input('Kp','value'),
     Input('Ki','value'),
     Input('Kd','value'),
     Input('tank-length','value'),
     Input('tank-width','value'),
     Input('regulator-selector','value'),
     Input('anti-windup-checkbox','value')]
)
def update_plot(initial_height, setpoint, simulation_time, Kp, Ki, Kd,
                tank_length, tank_width, regulator_type, anti_windup):
    try:
        tank = Tank(tank_length, tank_width, max_height=10.0)
        controller = PIDController(Kp, Ki, Kd, anti_windup='anti-windup' in anti_windup)
        sim = Simulation(tank, controller)
        time, y, u, inflow, e_arr = sim.run(initial_height, setpoint, simulation_time, regulator_type)

        return wykres_wysokosci(time, y, setpoint), wykres_doplywu(time, inflow), wykres_uchybu(time, e_arr)
    except:
        empty = go.Figure()
        return empty, empty, empty

if __name__ == '__main__':
    app.run(debug=True)
