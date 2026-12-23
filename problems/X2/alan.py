"""alan

Set:          X2, MINLPLib
Application:  Portfolio Optimization
Type:         MIQP, minimize
Solver size:  13 variables (4 integer), 7 equations, 5 slacks
Model:        8 variables, 7 constraints (2 equalities), 20 linear or quadratic nonzeros
Features:     convex; mixed binary
Reference:    2.925, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       alan.nl
Also in:      X1/alan, X3/alan
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.302884615384618, lb=0))
    x.append(m.Var(0.0865384615384593, lb=0))
    x.append(m.Var(0.504807692307693, lb=0))
    x.append(m.Var(0.10576923076923, lb=0))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Equation(8*x[0] + 9*x[1] + 12*x[2] + 7*x[3] == 10)
    m.Equation(x[0] - x[4] <= 0)
    m.Equation(x[1] - x[5] <= 0)
    m.Equation(x[2] - x[6] <= 0)
    m.Equation(x[3] - x[7] <= 0)
    m.Equation(x[4] + x[5] + x[6] + x[7] <= 3)
    m.Minimize(x[0]*(4*x[0] + 3*x[1] - x[2]) + x[1]*(3*x[0] + 6*x[1] + x[2]) + x[2]*(x[1] - x[0] + 10*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
