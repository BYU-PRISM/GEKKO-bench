"""Rat42_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Rat42, start 2
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp division
Reference:    8.0565229338, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Rat42_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(75))
    x.append(m.Var(2.5))
    x.append(m.Var(0.07))
    m.Minimize((8.93 - x[0]/(m.exp(x[1] - 9*x[2]) + 1))**2 + (10.8 - x[0]/(m.exp(x[1] - 14*x[2]) + 1))**2
        + (18.59 - x[0]/(m.exp(x[1] - 21*x[2]) + 1))**2 + (22.33 - x[0]/(m.exp(x[1] - 28*x[2]) + 1))**2
        + (39.35 - x[0]/(m.exp(x[1] - 42*x[2]) + 1))**2 + (56.11 - x[0]/(m.exp(x[1] - 57*x[2]) + 1))**2
        + (61.73 - x[0]/(m.exp(x[1] - 63*x[2]) + 1))**2 + (64.62 - x[0]/(m.exp(x[1] - 70*x[2]) + 1))**2
        + (67.08 - x[0]/(m.exp(x[1] - 79*x[2]) + 1))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
