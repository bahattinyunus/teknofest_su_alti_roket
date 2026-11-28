import time
from typing import Optional


class PIDController:
    """
    Discrete PID controller with optional explicit dt, anti-windup clamping,
    and derivative-on-measurement to prevent derivative kick on setpoint changes.
    """

    def __init__(self,
                 kp: float,
                 ki: float,
                 kd: float,
                 setpoint: float = 0.0,
                 min_output: Optional[float] = None,
                 max_output: Optional[float] = None,
                 derivative_on_measurement: bool = False):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint
        self.min_output = min_output
        self.max_output = max_output
        self.derivative_on_measurement = derivative_on_measurement

        self.prev_error = 0.0
        self.prev_measurement: Optional[float] = None
        self.integral = 0.0
        self.last_time = time.time()

    def reset(self):
        self.prev_error = 0.0
        self.prev_measurement = None
        self.integral = 0.0
        self.last_time = time.time()

    def update(self, current_value: float, dt: Optional[float] = None) -> float:
        if dt is None:
            now = time.time()
            dt = now - self.last_time
            if dt <= 0:
                dt = 0.001
            self.last_time = now
        elif dt <= 0:
            dt = 0.001

        error = self.setpoint - current_value
        self.integral += error * dt

        # Anti-windup integral clamp when output limits are set
        if self.ki > 0.0 and self.min_output is not None and self.max_output is not None:
            max_i = self.max_output / self.ki
            min_i = self.min_output / self.ki
            self.integral = max(min_i, min(max_i, self.integral))

        if self.derivative_on_measurement:
            if self.prev_measurement is None:
                derivative = 0.0
            else:
                derivative = -(current_value - self.prev_measurement) / dt
            self.prev_measurement = current_value
        else:
            derivative = (error - self.prev_error) / dt

        output = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)

        if self.min_output is not None:
            output = max(self.min_output, output)
        if self.max_output is not None:
            output = min(self.max_output, output)

        self.prev_error = error
        return output

    def set_setpoint(self, setpoint: float):
        self.setpoint = setpoint
        self.integral = 0.0  # Reset integral on setpoint change to avoid windup
