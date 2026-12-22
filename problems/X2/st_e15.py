"""st_e15

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  8 variables (3 integer), 5 equations, 3 slacks
Model:        5 variables, 5 constraints (2 equalities), 14 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: powers
Reference:    7.667180069, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e15.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[2] + x[0]**2 == 1.25)
    m.Equation(1.5*x[3] + x[1]**1.5 == 3)
    m.Equation(x[0] + x[2] <= 1.6)
    m.Equation(1.333*x[1] + x[3] <= 3)
    m.Equation(x[4] - x[2] - x[3] <= 0)
    m.Minimize(2*x[0] + 3*x[1] + 1.5*x[2] + 2*x[3] - 0.5*x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
