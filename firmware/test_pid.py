from pid import PID


def test_output_saturated():
    pid = PID(kp=10, ki=0, kd=0, out_min=-1, out_max=1)
    assert pid.update(setpoint=100, measured=0, dt=0.01) == 1


def test_output_within_limits_is_proportional():
    pid = PID(kp=0.5, ki=0, kd=0, out_min=-1, out_max=1)
    assert abs(pid.update(setpoint=1, measured=0, dt=0.01) - 0.5) < 1e-9


def test_anti_windup_integral_bounded():
    pid = PID(kp=1, ki=1, kd=0, out_min=-1, out_max=1)
    for _ in range(1000):
        pid.update(100, 0, 0.01)
    assert abs(pid.integral) < 10
