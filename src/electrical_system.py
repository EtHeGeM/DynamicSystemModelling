import numpy as np
import matplotlib.pyplot as plt
import control as ct
from pathlib import Path

def run_electrical_analysis(output_dir):
    """Performs Section B2 analysis."""
    # Base parameters
    R1, L, C = 8, 0.4, 50e-6
    R2 = 80
    
    # Transfer Function G(s) = 1 / (LC s^2 + RC s + 1)
    def get_sys(R):
        num = [1]
        den = [L*C, R*C, 1]
        return ct.TransferFunction(num, den)
    
    sys1 = get_sys(R1)
    sys2 = get_sys(R2)
    
    # Step Response
    t1, y1 = ct.step_response(sys1)
    t2, y2 = ct.step_response(sys2)
    
    # Peak detection for R=8
    peak_y1 = np.max(y1)
    peak_t1 = t1[np.argmax(y1)]
    
    plt.figure(figsize=(10, 6))
    plt.plot(t1, y1, 'b-', label=f'R = {R1} \u03a9 (Original)')
    plt.plot(t2, y2, 'r--', label=f'R = {R2} \u03a9 (High Resistance)')
    plt.annotate(f'Peak: {peak_y1:.2f}V', xy=(peak_t1, peak_y1), xytext=(peak_t1+0.05, peak_y1+0.1),
                 arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=5))
    plt.title('Electrical System (RLC) Step Response: Resistance Comparison')
    plt.xlabel('Time (s)')
    plt.ylabel('Capacitor Voltage Vc(t)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    step_fig_path = Path(output_dir) / 'electrical_step_comparison.png'
    plt.savefig(step_fig_path, dpi=300)
    plt.close()
    
    # 1 Hz Sinusoidal Response for R=8
    f_hz = 1
    w = 2 * np.pi * f_hz
    t_sine = np.linspace(0, 3, 1000)
    u_sine = np.sin(w * t_sine)
    t_out, y_out = ct.forced_response(sys1, T=t_sine, U=u_sine)
    
    plt.figure(figsize=(10, 6))
    plt.plot(t_sine, u_sine, 'k--', alpha=0.5, label='Input Vin(t) = sin(2\u03c0t)')
    plt.plot(t_out, y_out, 'b-', label='Output Vc(t)')
    plt.title('RLC System Response to 1 Hz Sinusoidal Input (R=8 \u03a9)')
    plt.xlabel('Time (s)')
    plt.ylabel('Voltage (V)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    sine_fig_path = Path(output_dir) / 'electrical_sine_response.png'
    plt.savefig(sine_fig_path, dpi=300)
    plt.close()
    
    return {
        'R1': R1, 'R2': R2,
        'peak_v': peak_y1,
        'peak_t': peak_t1
    }

if __name__ == "__main__":
    import os
    os.makedirs('outputs/figures', exist_ok=True)
    e = run_electrical_analysis('outputs/figures')
    print(e)
