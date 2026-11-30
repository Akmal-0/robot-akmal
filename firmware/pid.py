class PID:
    """Pengendali PID sederhana dengan anti-windup (conditional integration)."""

    def __init__(self, kp, ki, kd, out_min=-1.0, out_max=1.0):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        derivative = (error - self.prev_error) / dt
        self.prev_error = error

        candidate = self.integral + error * dt
        out = self.kp * error + self.ki * candidate + self.kd * derivative

        if self.out_min < out < self.out_max:
            self.integral = candidate  # integrasi hanya bila belum jenuh
        return max(self.out_min, min(self.out_max, out))
