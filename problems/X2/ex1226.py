"""ex1226

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  9 variables (3 integer), 5 equations, 4 slacks
Model:        5 variables, 5 constraints (1 equalities), 12 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: powers
Reference:    -17.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1226.nl
Also in:      X1/ex1226
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, ub=10))
    x.append(m.Var(1, lb=1, ub=6))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(8*x[0] - 2*(x[0]**0.5*x[1]**2) + 11*x[1] + 2*x[1]**2 - 2*x[1]**0.5 <= 39)
    m.Equation(x[0] - x[1] <= 3)
    m.Equation(3*x[0] + 2*x[1] <= 24)
    m.Equation(x[1] - x[2] - 2*x[3] - 4*x[4] == 1)
    m.Equation(x[3] + x[4] <= 1)
    m.Minimize(3*x[1] - 5*x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
