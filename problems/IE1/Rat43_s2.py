"""Rat43_s2

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set Rat43, start 2
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp division powers
Reference:    8786.404908, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       Rat43_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(700))
    x.append(m.Var(5))
    x.append(m.Var(0.75))
    x.append(m.Var(1.3))
    m.Minimize((16.08 - x[0]/(m.exp(x[1] - x[2]) + 1)**(1/x[3]))**2
        + (33.83 - x[0]/(m.exp(x[1] - 2*x[2]) + 1)**(1/x[3]))**2
        + (65.8 - x[0]/(m.exp(x[1] - 3*x[2]) + 1)**(1/x[3]))**2
        + (97.2 - x[0]/(m.exp(x[1] - 4*x[2]) + 1)**(1/x[3]))**2
        + (191.55 - x[0]/(m.exp(x[1] - 5*x[2]) + 1)**(1/x[3]))**2
        + (326.2 - x[0]/(m.exp(x[1] - 6*x[2]) + 1)**(1/x[3]))**2
        + (386.87 - x[0]/(m.exp(x[1] - 7*x[2]) + 1)**(1/x[3]))**2
        + (520.53 - x[0]/(m.exp(x[1] - 8*x[2]) + 1)**(1/x[3]))**2
        + (590.03 - x[0]/(m.exp(x[1] - 9*x[2]) + 1)**(1/x[3]))**2
        + (651.92 - x[0]/(m.exp(x[1] - 10*x[2]) + 1)**(1/x[3]))**2
        + (724.93 - x[0]/(m.exp(x[1] - 11*x[2]) + 1)**(1/x[3]))**2
        + (699.56 - x[0]/(m.exp(x[1] - 12*x[2]) + 1)**(1/x[3]))**2
        + (689.96 - x[0]/(m.exp(x[1] - 13*x[2]) + 1)**(1/x[3]))**2
        + (637.56 - x[0]/(m.exp(x[1] - 14*x[2]) + 1)**(1/x[3]))**2
        + (717.41 - x[0]/(m.exp(x[1] - 15*x[2]) + 1)**(1/x[3]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
