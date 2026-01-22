import plotly.graph_objects as go
import plotly.express as px

def wykres_wysokosci(time, y, setpoint):
    fig = px.line(x=time, y=y, labels={'x':'Czas (s)', 'y':'Wysokość Cieczy (m)'}, title='Poziom cieczy')
    fig.add_hline(y=setpoint, line_dash="dash", line_color="red", annotation_text="Setpoint")
    return fig

def wykres_doplywu(time, inflow):
    return px.line(x=time, y=inflow, labels={'x':'Czas (s)', 'y':'Dopływ (m^3/s)'}, title='Dopływ')

def wykres_uchybu(time, e_arr):
    return px.line(x=time, y=e_arr, labels={'x':'Czas (s)', 'y':'Uchyb (m)'}, title='Uchyb')
