# Liquid Tank Simulation with PID Controller

This is a simple Python web application that simulates the liquid level in a tank using a PI, PD, or PID controller.  
The interface is built with Dash and allows interactive adjustment of controller parameters, tank dimensions, simulation time, and enabling anti-windup. The app displays three interactive plots: liquid level, inflow, and error.

## Features

- Simulation of liquid level in a tank with inflow and outflow
- Choice of controller type: PI, PD, or PID
- Adjustable controller parameters: Kp, Ki, Kd
- Option to enable anti-windup
- Set tank dimensions (length and width)
- Define simulation time
- Interactive plots:
  - Liquid level
  - Inflow
  - Error


## How to Run

1.Install the required libraries by running: pip install -r requirements.txt

2.Run the application using: python app.py

3.Open the web application in your browser – Dash will provide the local address.

## Requirements

The project requires the following Python libraries: dash, plotly, numpy, pandas. All files (app.py, simulation.py, plots.py) should be in the same folder.
