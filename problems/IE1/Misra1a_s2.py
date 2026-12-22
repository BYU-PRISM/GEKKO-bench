"""Misra1a_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Misra1a, start 2
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp
Reference:    0.12455138894, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Misra1a_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(250))
    x.append(m.Var(0.0005))
    m.Minimize((10.07 - x[0]*(1 - m.exp(-(77.6*x[1]))))**2 + (14.73 - x[0]*(1 - m.exp(-(114.9*x[1]))))**2
        + (17.94 - x[0]*(1 - m.exp(-(141.1*x[1]))))**2 + (23.93 - x[0]*(1 - m.exp(-(190.8*x[1]))))**2
        + (29.61 - x[0]*(1 - m.exp(-(239.9*x[1]))))**2 + (35.18 - x[0]*(1 - m.exp(-(289*x[1]))))**2
        + (40.02 - x[0]*(1 - m.exp(-(332.8*x[1]))))**2 + (44.82 - x[0]*(1 - m.exp(-(378.4*x[1]))))**2
        + (50.76 - x[0]*(1 - m.exp(-(434.8*x[1]))))**2 + (55.05 - x[0]*(1 - m.exp(-(477.3*x[1]))))**2
        + (61.01 - x[0]*(1 - m.exp(-(536.8*x[1]))))**2 + (66.4 - x[0]*(1 - m.exp(-(593.1*x[1]))))**2
        + (75.47 - x[0]*(1 - m.exp(-(689.1*x[1]))))**2 + (81.78 - x[0]*(1 - m.exp(-(760*x[1]))))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
