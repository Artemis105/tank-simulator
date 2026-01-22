import numpy as np

class Tank:
    def __init__(self, length: float, width: float, Q_w: float=0.1, Q_d: float=0.05, max_height: float=None):
        self.length = max(length, 0.1)
        self.width = max(width, 0.1)
        self.A = self.length * self.width
        self.Q_w = Q_w
        self.Q_d = Q_d
        self.max_height = max_height

    def dydt(self, y: float, u: float) -> float:
        y = max(y, 0.0)
        return self.Q_w * u - self.Q_d * np.sqrt(y / self.A)

class PIDController:
    def __init__(self, Kp=1.0, Ki=0.0, Kd=0.0, anti_windup=False):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.anti_windup = anti_windup
        self.I = 0.0
        self.previous_error = 0.0

    def step(self, setpoint, current_value, regulator_type='PID'):
        e = setpoint - current_value
        self.I += e
        D = e - self.previous_error

        if regulator_type == 'PI':
            output = self.Kp * e + self.Ki * self.I
        elif regulator_type == 'PD':
            output = self.Kp * e + self.Kd * D
        elif regulator_type == 'PID':
            output = self.Kp * e + self.Ki * self.I + self.Kd * D
        else:
            raise ValueError(f'Nieznany typ regulatora: {regulator_type}')

        if self.anti_windup:
            output = np.clip(output, 0.0, 1.0)
            if output >= 1.0 or output <= 0.0:
                self.I -= e

        self.previous_error = e
        return np.clip(output, 0.0, 1.0), e

class Simulation:
    def __init__(self, tank: Tank, controller: PIDController, dt=0.1):
        self.tank = tank
        self.controller = controller
        self.dt = dt

    def run(self, initial_height, setpoint, simulation_time, regulator_type='PID'):
        if simulation_time <= 0:
            raise ValueError("Czas symulacji musi być większy od 0")
        n = int(simulation_time / self.dt)
        y = np.zeros(n)
        u = np.zeros(n)
        inflow = np.zeros(n)
        e_arr = np.zeros(n)
        y[0] = max(initial_height, 0.0)

        for i in range(n-1):
            u[i], e_arr[i] = self.controller.step(setpoint, y[i], regulator_type)
            inflow[i] = self.tank.Q_w * u[i]
            y[i+1] = y[i] + self.tank.dydt(y[i], u[i]) * self.dt
            if self.tank.max_height is not None:
                y[i+1] = min(y[i+1], self.tank.max_height)

        time = np.arange(0, simulation_time, self.dt)
        return time, y, u, inflow, e_arr
