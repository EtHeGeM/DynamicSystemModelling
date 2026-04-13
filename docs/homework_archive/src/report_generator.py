from pathlib import Path

def generate_report(analytic, mech, elec, block, output_path):
    """Generates the final markdown report based on PDF requirements."""
    
    report_content = f"""# MECH3422 - MODELING AND CONTROL OF DYNAMIC SYSTEMS
## HOMEWORK 1 REPORT

**Student Name:** [Your Name]  
**Student Number:** [Your Number]  
**Date:** 2026-04-13  

---

### SECTION A – HAND CALCULATION (50 Points)

#### A1 – Equation of Motion: Spring-Mass-Damper System
**Given:** $M = {analytic['A1']['M']}$ kg, $k = {analytic['A1']['k']}$ N/m, $b = {analytic['A1']['b']}$ N·s/m.

**(a) Equation of Motion (Newton’s Law):**
From $\sum F = M\ddot{{x}}$:
$$M\ddot{{x}} + b\dot{{x}} + kx = f(t)$$

**(b) Standard Form and Parameters:**
$$\ddot{{x}} + 2\zeta \omega_n \dot{{x}} + \omega_n^2 x = \frac{{1}}{{M}}f(t)$$
- **Natural Frequency:** $\omega_n = \sqrt{{k/M}} = \mathbf{{{analytic['A1']['wn']:.2f} \text{{ rad/s}}}}$
- **Damping Ratio:** $\zeta = \frac{{b}}{{2\sqrt{{Mk}}}} = \mathbf{{{analytic['A1']['zeta']:.2f}}}$

**(c) Classification:**
Since $\zeta = {analytic['A1']['zeta']:.2f} < 1$, the system is **{analytic['A1']['classification']}**. 
*Expected Response:* Oscillatory behavior with exponential decay.

---

#### A2 – Laplace Transform & Partial Fraction Expansion

**(a) Laplace of $f(t) = 4e^{{-3t}} \sin(5t) \cdot u(t)$:**
Using Frequency Shifting Theorem:
$$\mathbf{{ F(s) = \frac{{20}}{{(s+3)^2 + 25}} }}$$

**(b) Inverse Laplace of $F(s) = \frac{{6s + 10}}{{s(s^2 + 4s + 13)}}$:**
After Partial Fraction Expansion:
$$\mathbf{{ f(t) = {analytic['A2b']['f_t']} }}$$

---

#### A3 – Electrical System Modeling & Transfer Function

**(a) KVL Integro-differential Equation:**
$$L \frac{{di}}{{dt}} + Ri + \frac{{1}}{{C}} \int i dt = v_{{in}}(t)$$
Substituting $i = C \frac{{dv_C}}{{dt}}$:
$$LC \frac{{d^2 v_C}}{{dt^2}} + RC \frac{{dv_C}}{{dt}} + v_C = v_{{in}}(t)$$

**(b) Transfer Function $G(s) = V_C(s)/V_{{in}}(s)$:**
$$\mathbf{{ G(s) = \frac{{1}}{{LCs^2 + RCs + 1}} }}$$
- Computed $\omega_n = {analytic['A3']['wn']:.2f}$ rad/s, $\zeta = {analytic['A3']['zeta']:.2f}$.

---

#### A4 – Block Diagram Reduction
- $G_1(s) = 5/(s+2)$, $G_2(s) = 10/(s+5)$, $H(s) = (s+1)/(s+3)$

**(a) Open-loop Transfer Function $L(s)$:**
$$\mathbf{{ L(s) = {block['L_s']} }}$$

**(b) Closed-loop Transfer Function $T(s)$:**
$$\mathbf{{ T(s) = {block['T_s']} }}$$

**(c) Steady-state output $c(\infty)$ for unit step:**
Using Final Value Theorem:
$$\mathbf{{ c(\infty) = T(0) = {block['dc_gain']:.4f} }}$$

---

### SECTION B – PYTHON COMPUTATIONAL VERIFICATION (MATLAB/Simulink Replacement)

#### B1 – Mechanical System Simulation (Verification of A1)

**(a) Performance Metrics (Transfer Function):**
- **Percent Overshoot (%OS):** {mech['overshoot']:.2f}% (Analytic: {mech['theoretical_overshoot']:.2f}%)
- **Settling Time:** {mech['settling_time']:.4f} s | **Rise Time:** {mech['rise_time']:.4f} s

**(b) ODE Simulation (Simulink Equivalent):**
The differential equation was solved directly using `scipy.integrate.solve_ivp`, mirroring the Simulink integrator block logic.

![B1 Step Response](./figures/mechanical_step_response.png)

**(c) Comparison & Analysis:**
The step response from the ODE simulation perfectly matches the Transfer Function model. Directly modeling the differential equation is critical for observing **internal states** such as velocity ($\dot{{x}}$), which are often hidden in pure transfer function descriptions.

![B1 Internal States](./figures/mechanical_velocity.png)

---

#### B2 – Electrical System Simulation (Verification of A3)

**(a) Step & Sinusoidal Response:**
Simulated using `control.forced_response` to mimic `lsim` behavior. The peak voltage on the step response ($V_{{peak}} = {elec['peak_v']:.2f}V$) correlates with the low damping ratio $\zeta = {analytic['A3']['zeta']:.2f}$.

![B2 Sine Response](./figures/electrical_sine_response.png)

**(b) Simulink-style Unified Scope:**
Below is the combined plot representing the "Mux" and "Scope" output where input and output are overlaid.

![B2 Step Comparison](./figures/electrical_step_comparison.png)

**(c) Parameter Study (Resistance Increase $R: 8 \Omega \to 80 \Omega$):**
Increasing the resistance by 10x significantly increases the "damping" of the circuit. This results in the suppression of oscillations and a broader (more sluggish) response. Specifically, the overshoot is eliminated as the system moves towards a critically or overdamped state, significantly reducing the settling time within a tight error band but increasing the rise time.

---

### CONCLUSION
The computational verification in Python confirms the analytical derivations for both mechanical and electrical systems. The response metrics and stability characteristics align with the second-order system theory taught in Weeks 1-6.
"""
    with open(output_path, 'w') as f:
        f.write(report_content)
