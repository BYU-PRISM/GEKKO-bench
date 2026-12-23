"""Misra1c_s1

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Misra1c, start 1
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: powers
Reference:    0.040966836971, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Misra1c_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(500))
    x.append(m.Var(0.0001))
    m.Minimize((10.07 - x[0]*(1 - (155.2*x[1] + 1)**(-0.5)))**2 + (14.73 - x[0]*(1 - (229.8*x[1] + 1)**(-0.5)))**2
        + (17.94 - x[0]*(1 - (282.2*x[1] + 1)**(-0.5)))**2
        + (23.93 - x[0]*(1 - (381.6*x[1] + 1)**(-0.5)))**2
        + (29.61 - x[0]*(1 - (479.8*x[1] + 1)**(-0.5)))**2
        + (35.18 - x[0]*(1 - (578*x[1] + 1)**(-0.5)))**2
        + (40.02 - x[0]*(1 - (665.6*x[1] + 1)**(-0.5)))**2
        + (44.82 - x[0]*(1 - (756.8*x[1] + 1)**(-0.5)))**2
        + (50.76 - x[0]*(1 - (869.6*x[1] + 1)**(-0.5)))**2
        + (55.05 - x[0]*(1 - (954.6*x[1] + 1)**(-0.5)))**2
        + (61.01 - x[0]*(1 - (1073.6*x[1] + 1)**(-0.5)))**2
        + (66.4 - x[0]*(1 - (1186.2*x[1] + 1)**(-0.5)))**2
        + (75.47 - x[0]*(1 - (1378.2*x[1] + 1)**(-0.5)))**2
        + (81.78 - x[0]*(1 - (1520*x[1] + 1)**(-0.5)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
