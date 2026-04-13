import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent))

from backend.engine import ControlEngine
import numpy as np

def verify():
    print("--- VERIFICATION OF CONTROL ENGINE ---")
    
    # 1. Mechanical System Verification
    # M=3, k=270, b=18
    # wn = sqrt(270/3) = sqrt(90) = 9.4868
    # zeta = 18 / (2 * sqrt(3 * 270)) = 18 / (2 * sqrt(810)) = 18 / (2 * 28.46) = 0.3162
    
    mech_res = ControlEngine.analyze_mechanical(3, 270, 18)
    metrics = mech_res['metrics']
    
    print("\n[Mechanical System]")
    print(f"Expected wn: ~9.49, Computed: {np.sqrt(270/3):.4f}")
    print(f"Expected zeta: ~0.316, Computed: {18 / (2 * np.sqrt(3*270)):.4f}")
    print(f"Steady State (1/k): {1/270:.6f}, Engine: {metrics['steady_state']:.6f}")
    print(f"Overshoot (approx 35%): Engine: {metrics['overshoot']:.2f}%")
    
    # 2. Electrical System Verification
    # R=8, L=0.4, C=50e-6
    # G(s) = 1 / (LCs^2 + RCs + 1)
    # wn = 1/sqrt(LC) = 1/sqrt(0.4 * 50e-6) = 1/sqrt(20e-6) = 1/0.00447 = 223.6 rad/s
    # zeta = RC / (2 * sqrt(LC)) = (8 * 50e-6) / (2 * 0.00447) = 400e-6 / 0.00894 = 0.0447
    
    elec_res = ControlEngine.analyze_electrical(8, 0.4, 50e-6)
    e_metrics = elec_res['metrics']
    
    print("\n[Electrical System]")
    print(f"Expected wn: ~223.6, Computed: {1/np.sqrt(0.4*50e-6):.4f}")
    print(f"Expected zeta: ~0.045, Computed: {(8*50e-6)/(2*np.sqrt(0.4*50e-6)):.4f}")
    print(f"Steady State (1.0): Engine: {e_metrics['steady_state']:.6f}")
    print(f"Overshoot (approx 87%): Engine: {e_metrics['overshoot']:.2f}%")
    
    # 3. Stability check
    print(f"\n[Stability Check]")
    print(f"Mechanical Stable: {mech_res['is_stable']}")
    print(f"Electrical Stable: {elec_res['is_stable']}")

if __name__ == "__main__":
    verify()
