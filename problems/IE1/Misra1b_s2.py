"""Misra1b_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Misra1b, start 2
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: powers
Reference:    0.075464681533, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Misra1b_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(300))
    x.append(m.Var(0.0002))
    m.Minimize((10.07 - x[0]*(1 - (38.8*x[1] + 1)**(-2)))**2 + (14.73 - x[0]*(1 - (57.45*x[1] + 1)**(-2)))**2
        + (17.94 - x[0]*(1 - (70.55*x[1] + 1)**(-2)))**2 + (23.93 - x[0]*(1 - (95.4*x[1] + 1)**(-2)))**2
        + (29.61 - x[0]*(1 - (119.95*x[1] + 1)**(-2)))**2 + (35.18 - x[0]*(1 - (144.5*x[1] + 1)**(-2)))**2
        + (40.02 - x[0]*(1 - (166.4*x[1] + 1)**(-2)))**2 + (44.82 - x[0]*(1 - (189.2*x[1] + 1)**(-2)))**2
        + (50.76 - x[0]*(1 - (217.4*x[1] + 1)**(-2)))**2 + (55.05 - x[0]*(1 - (238.65*x[1] + 1)**(-2)))**2
        + (61.01 - x[0]*(1 - (268.4*x[1] + 1)**(-2)))**2 + (66.4 - x[0]*(1 - (296.55*x[1] + 1)**(-2)))**2
        + (75.47 - x[0]*(1 - (344.55*x[1] + 1)**(-2)))**2 + (81.78 - x[0]*(1 - (380*x[1] + 1)**(-2)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
