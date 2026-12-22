"""flay02m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  24 variables (4 integer), 11 equations, 10 slacks
Model:        14 variables, 11 constraints (1 equalities), 36 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    37.94733192, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       flay02m.nl
Also in:      X3/flay02m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x += [m.Var(0, lb=0, ub=29) for _ in range(4)]
    x.append(m.Var(1, lb=1, ub=40))
    x.append(m.Var(1, lb=1, ub=50))
    x += [m.Var(0, lb=0, ub=30) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(40/x[0] - x[6] <= 0)
    m.Equation(50/x[1] - x[7] <= 0)
    m.Equation(x[8] - x[2] - x[6] >= 0)
    m.Equation(x[8] - x[3] - x[7] >= 0)
    m.Equation(x[9] - x[0] - x[4] >= 0)
    m.Equation(x[9] - x[1] - x[5] >= 0)
    m.Equation(x[2] - x[3] + x[6] + 69*x[10] <= 69)
    m.Equation(x[3] - x[2] + x[7] + 79*x[11] <= 79)
    m.Equation(x[0] + x[4] - x[5] + 69*x[12] <= 69)
    m.Equation(x[1] - x[4] + x[5] + 79*x[13] <= 79)
    m.Equation(x[10] + x[11] + x[12] + x[13] == 1)
    m.Minimize(2*x[8] + 2*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
