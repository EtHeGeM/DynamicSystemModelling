import numpy as np
import matplotlib.pyplot as plt
import control as ct
from scipy.integrate import solve_ivp
from pathlib import Path

def compute_step_metrics(t, y):
    """Numerically compute step response metrics."""
    ss_value = y[-1]
    peak_value = np.max(y)
    peak_idx = np.argmax(y)
    peak_time = t[peak_idx]
    
    overshoot = (peak_value - ss_value) / ss_value * 100 if ss_value != 0 else 0
    
    # 2% settling time
    indices = np.where(np.abs(y - ss_value) > 0.02 * ss_value)[0]
    settling_time = t[indices[-1]] if len(indices) > 0 else 0
    
    # 10% to 90% rise time
    idx10 = np.where(y >= 0.1 * ss_value)[0][0]
    idx90 = np.where(y >= 0.9 * ss_value)[0][0]
    rise_time = t[idx90] - t[idx10]
    
    return {
        'steady_state': ss_value,
        'peak_value': peak_value,
        'peak_time': peak_time,
        'overshoot': overshoot,
        'settling_time': settling_time,
        'rise_time': rise_time
    }

def run_mechanical_analysis(output_dir):
    """Performs Section B1 analysis."""
    M, k, b = 3, 270, 18
    num = [1]
    den = [M, b, k]
    sys = ct.TransferFunction(num, den)
    
    # Step response
    t_step, y_step = ct.step_response(sys)
    metrics = compute_step_metrics(t_step, y_step)
    
    # Theoretical overshoot
    wn = np.sqrt(k / M)
    zeta = b / (2 * np.sqrt(M * k))
    theoretical_overshoot = np.exp(-zeta * np.pi / np.sqrt(1 - zeta**2)) * 100 if zeta < 1 else 0
    metrics['theoretical_overshoot'] = theoretical_overshoot
    
    # ODE Simulation
    def f(t, state):
        x, x_dot = state
        # Force is unit step: f(t) = 1 for t >= 0
        force = 1.0
        x_ddot = (force - b * x_dot - k * x) / M
        return [x_dot, x_ddot]
    
    t_span = (0, t_step[-1])
    t_eval = np.linspace(0, t_step[-1], 500)
    sol = solve_ivp(f, t_span, [0, 0], t_eval=t_eval)
    
    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(t_step, y_step, 'r-', linewidth=2, label='Transfer Function Response')
    plt.plot(sol.t, sol.y[0], 'b--', linewidth=1.5, label='ODE (State-Space) Response')
    plt.axhline(metrics['steady_state'], color='g', linestyle=':', label='Steady State')
    plt.title('Mechanical System Unit Step Response Comparison')
    plt.xlabel('Time (s)')
    plt.ylabel('Displacement x(t)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    fig_path = Path(output_dir) / 'mechanical_step_response.png'
    plt.savefig(fig_path, dpi=300)
    plt.close()
    
    # Velocity plot to show internal states
    plt.figure(figsize=(10, 4))
    plt.plot(sol.t, sol.y[1], 'm-', label='Velocity (x_dot)')
    plt.title('Internal State: Velocity from ODE Simulation')
    plt.xlabel('Time (s)')
    plt.ylabel('Velocity (m/s)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    vel_fig_path = Path(output_dir) / 'mechanical_velocity.png'
    plt.savefig(vel_fig_path, dpi=300)
    plt.close()
    
    return metrics

if __name__ == "__main__":
    import os
    os.makedirs('outputs/figures', exist_ok=True)
    m = run_mechanical_analysis('outputs/figures')
    print(m)
