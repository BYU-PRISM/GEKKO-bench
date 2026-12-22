"""ex1225

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  16 variables (6 integer), 10 equations, 8 slacks
Model:        8 variables, 10 constraints (2 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: powers
Reference:    31.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex1225.nl
Also in:      X1/ex1225
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=5) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(x[0]**1.2*x[1]**1.7 - 7*x[0] - 9*x[1] <= -24)
    m.Equation(-x[0] - 2*x[1] <= -5)
    m.Equation(x[1] - 3*x[0] <= 1)
    m.Equation(4*x[0] - 3*x[1] <= 11)
    m.Equation(x[0] - x[2] - 2*x[3] - 4*x[4] == 1)
    m.Equation(x[1] - x[5] - 2*x[6] - 4*x[7] == 1)
    m.Equation(x[2] + x[4] <= 1)
    m.Equation(x[5] + x[7] <= 1)
    m.Equation(x[3] + x[4] <= 1)
    m.Equation(x[6] + x[7] <= 1)
    m.Minimize(7*x[0] + 10*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
