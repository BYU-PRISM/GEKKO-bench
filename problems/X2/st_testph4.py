"""st_testph4

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  13 variables (3 integer), 10 equations, 10 slacks
Model:        3 variables, 10 constraints (0 equalities), 24 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only
Reference:    -80.5, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_testph4.nl
Also in:      X1/st_testph4, X3/st_testph4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=100, integer=integer) for _ in range(3)]
    m.Equation(x[0] <= 4)
    m.Equation(x[1] <= 4)
    m.Equation(x[2] <= 4)
    m.Equation(2*x[0] + 3*x[1] + 4*x[2] <= 35)
    m.Equation(2*x[0] + 3*x[1] - 4*x[2] <= 19)
    m.Equation(2*x[0] - 3*x[1] + 4*x[2] <= 23)
    m.Equation(3*x[1] - 2*x[0] + 4*x[2] <= 27)
    m.Equation(2*x[0] - 3*x[1] - 4*x[2] <= 7)
    m.Equation(4*x[2] - 2*x[0] - 3*x[1] <= 15)
    m.Equation(3*x[1] - 2*x[0] - 4*x[2] <= 11)
    m.Minimize(3.5*(x[0]*x[0]) - 35*x[0] + 0.5*(x[1]*x[1]) + 3*x[1] + 2*(x[2]*x[2]) + 4*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
