import sympy as sp

def run_analytic_derivations():
    """Performs analytical derivations for Section A."""
    results = {}

    # A1 - Mechanical System
    M, k, b = 3, 270, 18
    # Standard form: s^2 + (b/M)s + (k/M) = 0
    # wn^2 = k/M
    wn = sp.sqrt(k / M)
    # 2 * zeta * wn = b/M
    zeta = (b / M) / (2 * wn)
    
    classification = ""
    if zeta < 1:
        classification = "Underdamped"
    elif zeta == 1:
        classification = "Critically Damped"
    else:
        classification = "Overdamped"

    results['A1'] = {
        'M': M, 'k': k, 'b': b,
        'wn': float(wn),
        'zeta': float(zeta),
        'classification': classification
    }

    # A2 - Laplace Transform
    s, t = sp.symbols('s t')
    
    # (a) f(t) = 4 * exp(-3*t) * sin(5*t)
    f_t = 4 * sp.exp(-3*t) * sp.sin(5*t)
    F_s = sp.laplace_transform(f_t, t, s, noconds=True)
    results['A2a'] = {
        'f_t': str(f_t),
        'F_s': str(sp.simplify(F_s))
    }

    # (b) Inverse Laplace
    # F(s) = (6s + 10) / ( s ( s^2 + 4s + 13 ) )
    F_s_b = (6*s + 10) / (s * (s**2 + 4*s + 13))
    f_t_b = sp.inverse_laplace_transform(F_s_b, s, t)
    results['A2b'] = {
        'F_s': str(F_s_b),
        'f_t': str(sp.simplify(f_t_b))
    }

    # A3 - Electrical System
    R, L, C = 8, 0.4, 50e-6
    # G(s) = 1 / (L*C*s^2 + R*C*s + 1)
    wn_elec = 1 / sp.sqrt(L * C)
    zeta_elec = (R / L) / (2 * wn_elec)
    
    results['A3'] = {
        'R': R, 'L': L, 'C': C,
        'wn': float(wn_elec),
        'zeta': float(zeta_elec)
    }

    # A4 - Block Diagram
    G1 = 5 / (s + 2)
    G2 = 10 / (s + 5)
    H = (s + 1) / (s + 3)
    
    L_s = G1 * G2 * H
    T_s = (G1 * G2) / (1 + G1 * G2 * H)
    T_s_simplified = sp.simplify(T_s)
    
    # Final Value Theorem for unit step: lim_{s->0} s * T(s) * (1/s) = T(0)
    steady_state = T_s_simplified.subs(s, 0)
    
    results['A4'] = {
        'L_s': str(sp.simplify(L_s)),
        'T_s': str(T_s_simplified),
        'steady_state': float(steady_state)
    }

    return results

if __name__ == "__main__":
    res = run_analytic_derivations()
    for k, v in res.items():
        print(f"{k}: {v}")
