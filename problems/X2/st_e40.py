"""st_e40

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  8 variables (3 integer), 8 equations, 4 slacks
Model:        4 variables, 8 constraints (4 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; quadratic constraints; nonlinear constraints
Reference:    30.4142135, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e40.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=12, integer=integer) for _ in range(3)]
    x.append(m.Var(0))
    m.Equation(x[3] - 0.15*(x[0]*x[1]) - 0.14142135*(x[1]*x[2]) - 0.1319*(x[0]*x[2]) == 0)
    m.Equation((x[0] - 1)*(x[0] - 2)*(x[0] - 3)*(x[0] - 5)*(x[0] - 8)*(x[0] - 10)*(x[0] - 12) == 0)
    m.Equation((x[1] - 1)*(x[1] - 2)*(x[1] - 3)*(x[1] - 5)*(x[1] - 8)*(x[1] - 10)*(x[1] - 12) == 0)
    m.Equation((x[2] - 1)*(x[2] - 2)*(x[2] - 3)*(x[2] - 5)*(x[2] - 8)*(x[2] - 10)*(x[2] - 12) == 0)
    m.Equation(1.7317*x[1] + 1.03366*x[2] - x[3] <= 0)
    m.Equation(0.634*x[0] + 2.828*x[2] - x[3] <= 0)
    m.Equation(0.5*x[0] - 2*x[1] - x[3] <= 0)
    m.Equation(2*x[1] - 0.5*x[0] - x[3] <= 0)
    m.Minimize(2*x[0] + x[1] + 1.4142135*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
