#include "pid.h"

static float clampf(float v, float lo, float hi)
{
    if (v < lo) {
        return lo;
    }
    if (v > hi) {
        return hi;
    }
    return v;
}

void pid_init(pid_t *pid, float kp, float ki, float kd, float dt)
{
    pid->kp = kp;
    pid->ki = ki;
    pid->kd = kd;
    pid->dt = dt;
    pid->out_min = -1.0f;
    pid->out_max = 1.0f;
    pid_reset(pid);
}

void pid_reset(pid_t *pid)
{
    pid->integral = 0.0f;
    pid->prev_error = 0.0f;
}

float pid_update(pid_t *pid, float setpoint, float measured)
{
    float error = setpoint - measured;
    float derivative;

    pid->integral += error * pid->dt;
    derivative = (error - pid->prev_error) / pid->dt;
    pid->prev_error = error;

    return clampf(pid->kp * error + pid->ki * pid->integral + pid->kd * derivative,
                  pid->out_min, pid->out_max);
}
