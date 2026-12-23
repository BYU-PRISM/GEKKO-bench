"""MGH10_s1

Set:          IE1, NIST nonlinear regression (StRD)
Application:  nonlinear regression to measured data, NIST data set MGH10, start 1
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained; functions: exp division
Reference:    87.945855171, optimal (NIST StRD certified residual sum of squares)
Checked:      model equals the source; same answer
Source:       MGH10_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2))
    x.append(m.Var(400000))
    x.append(m.Var(25000))
    m.Minimize((34780 - x[0]*m.exp(x[1]/(x[2] + 50)))**2 + (28610 - x[0]*m.exp(x[1]/(x[2] + 55)))**2
        + (23650 - x[0]*m.exp(x[1]/(x[2] + 60)))**2 + (19630 - x[0]*m.exp(x[1]/(x[2] + 65)))**2
        + (16370 - x[0]*m.exp(x[1]/(x[2] + 70)))**2 + (13720 - x[0]*m.exp(x[1]/(x[2] + 75)))**2
        + (11540 - x[0]*m.exp(x[1]/(x[2] + 80)))**2 + (9744 - x[0]*m.exp(x[1]/(x[2] + 85)))**2
        + (8261 - x[0]*m.exp(x[1]/(x[2] + 90)))**2 + (7030 - x[0]*m.exp(x[1]/(x[2] + 95)))**2
        + (6005 - x[0]*m.exp(x[1]/(x[2] + 100)))**2 + (5147 - x[0]*m.exp(x[1]/(x[2] + 105)))**2
        + (4427 - x[0]*m.exp(x[1]/(x[2] + 110)))**2 + (3820 - x[0]*m.exp(x[1]/(x[2] + 115)))**2
        + (3307 - x[0]*m.exp(x[1]/(x[2] + 120)))**2 + (2872 - x[0]*m.exp(x[1]/(x[2] + 125)))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
