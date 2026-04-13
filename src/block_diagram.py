import control as ct
import sympy as sp

def run_block_diagram_analysis():
    """Performs Section A4 and B confirmation."""
    # Numerical confirmation using python-control
    s_ct = ct.TransferFunction.s
    G1_ct = 5 / (s_ct + 2)
    G2_ct = 10 / (s_ct + 5)
    H_ct = (s_ct + 1) / (s_ct + 3)
    
    L_ct = G1_ct * G2_ct * H_ct
    T_ct = ct.feedback(G1_ct * G2_ct, H_ct)
    
    # Symbolic for pretty representation
    s = sp.symbols('s')
    G1 = 5 / (s + 2)
    G2 = 10 / (s + 5)
    H = (s + 1) / (s + 3)
    
    L_s = sp.simplify(G1 * G2 * H)
    T_s = sp.simplify((G1 * G2) / (1 + G1 * G2 * H))
    
    return {
        'L_s': str(L_s),
        'T_s': str(T_s),
        'dc_gain': float(sp.limit(T_s, s, 0))
    }

if __name__ == "__main__":
    b = run_block_diagram_analysis()
    print(b)
