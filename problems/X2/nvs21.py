"""nvs21

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  5 variables (2 integer), 2 equations, 2 slacks
Model:        3 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; inequality constraints only; nonlinear constraints
Reference:    -5.6847825, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs21.nl
Also in:      X1/nvs21
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.1, lb=0, ub=0.2))
    x += [m.Var(1, lb=0, ub=200, integer=integer) for _ in range(2)]
    m.Equation(-(x[1]**2*x[2]) >= -675)
    m.Equation(-(0.1*(x[1]**2*x[0]**2)) >= -0.419)
    m.Minimize(-(0.00201*(x[1]**4*x[2]*x[0]**2)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
