"""Misra1d_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Misra1d, start 2
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: division
Reference:    0.056419295283, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Misra1d_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(450))
    x.append(m.Var(0.0003))
    m.Minimize((10.07 - 77.6*(x[0]*x[1])/(77.6*x[1] + 1))**2 + (14.73 - 114.9*(x[0]*x[1])/(114.9*x[1] + 1))**2
        + (17.94 - 141.1*(x[0]*x[1])/(141.1*x[1] + 1))**2
        + (23.93 - 190.8*(x[0]*x[1])/(190.8*x[1] + 1))**2
        + (29.61 - 239.9*(x[0]*x[1])/(239.9*x[1] + 1))**2 + (35.18 - 289*(x[0]*x[1])/(289*x[1] + 1))**2
        + (40.02 - 332.8*(x[0]*x[1])/(332.8*x[1] + 1))**2
        + (44.82 - 378.4*(x[0]*x[1])/(378.4*x[1] + 1))**2
        + (50.76 - 434.8*(x[0]*x[1])/(434.8*x[1] + 1))**2
        + (55.05 - 477.3*(x[0]*x[1])/(477.3*x[1] + 1))**2
        + (61.01 - 536.8*(x[0]*x[1])/(536.8*x[1] + 1))**2 + (66.4 - 593.1*(x[0]*x[1])/(593.1*x[1] + 1))**2
        + (75.47 - 689.1*(x[0]*x[1])/(689.1*x[1] + 1))**2 + (81.78 - 760*(x[0]*x[1])/(760*x[1] + 1))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
