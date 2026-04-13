import numpy as np
import control as ct
from scipy.integrate import solve_ivp
import sympy as sp
from typing import Dict, Any, List

class ControlEngine:
    """Unified engine for symbolic and numerical control analysis."""
    
    @staticmethod
    def analyze_tf(num: List[float], den: List[float]) -> Dict[str, Any]:
        """Performs full analysis on a transfer function."""
        sys = ct.TransferFunction(num, den)
        
        # 1. Step Response
        t, y = ct.step_response(sys)
        
        # 2. Performance Metrics
        metrics = ControlEngine._calculate_metrics(t, y)
        
        # 3. Stability Analysis
        poles = sys.poles()
        zeros = sys.zeros()
        is_stable = np.all(np.real(poles) < 0)
        
        # 4. Symbolic Representation
        s = sp.Symbol('s')
        num_sp = sum(c * s**i for i, c in enumerate(reversed(num)))
        den_sp = sum(c * s**i for i, c in enumerate(reversed(den)))
        tf_latex = sp.latex(sp.simplify(num_sp / den_sp))
        
        return {
            "time": t.tolist(),
            "response": y.tolist(),
            "metrics": metrics,
            "poles": [[float(p.real), float(p.imag)] for p in poles],
            "zeros": [[float(z.real), float(z.imag)] for z in zeros],
            "is_stable": bool(is_stable),
            "latex": tf_latex
        }

    @staticmethod
    def analyze_mechanical(M: float, k: float, b: float) -> Dict[str, Any]:
        """Mechanical system specific analysis."""
        num = [1]
        den = [M, b, k]
        return ControlEngine.analyze_tf(num, den)

    @staticmethod
    def analyze_electrical(R: float, L: float, C: float) -> Dict[str, Any]:
        """Electrical system specific analysis."""
        # G(s) = 1 / (LCs^2 + RCs + 1)
        num = [1]
        den = [L*C, R*C, 1]
        return ControlEngine.analyze_tf(num, den)

    @staticmethod
    def _calculate_metrics(t: np.ndarray, y: np.ndarray) -> Dict[str, float]:
        ss_value = y[-1]
        peak_value = np.max(y)
        peak_idx = np.argmax(y)
        peak_time = t[peak_idx]
        
        overshoot = (peak_value - ss_value) / ss_value * 100 if abs(ss_value) > 1e-6 else 0
        
        # 2% settling time
        try:
            indices = np.where(np.abs(y - ss_value) > 0.02 * abs(ss_value))[0]
            settling_time = t[indices[-1]] if len(indices) > 0 else 0
        except:
            settling_time = 0
            
        # 10% to 90% rise time
        try:
            idx10 = np.where(y >= 0.1 * ss_value)[0][0]
            idx90 = np.where(y >= 0.9 * ss_value)[0][0]
            rise_time = t[idx90] - t[idx10]
        except:
            rise_time = 0
            
        return {
            "steady_state": float(ss_value),
            "peak_value": float(peak_value),
            "peak_time": float(peak_time),
            "overshoot": float(overshoot),
            "settling_time": float(settling_time),
            "rise_time": float(rise_time)
        }
