"""procsel

Set:          X2, MINLPLib
Application:  Process Flowsheets
Type:         MINLP, minimize
Solver size:  13 variables (3 integer), 7 equations, 3 slacks
Model:        10 variables, 7 constraints (4 equalities), 23 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: exp
Reference:    -1.923098738, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       procsel.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(m.exp(x[0]) - x[2] == 1)
    m.Equation(m.exp(0.833333333333333*x[1]) - x[3] == 1)
    m.Equation(x[6] - 0.9*x[5] == 0)
    m.Equation(x[5] - x[0] - x[1] - x[4] == 0)
    m.Equation(x[6] - 2*x[7] <= 0)
    m.Equation(x[0] - 4*x[8] <= 0)
    m.Equation(x[1] - 5*x[9] <= 0)
    m.Minimize(x[0] + 1.2*x[1] + 1.8*x[2] + 1.8*x[3] + 7*x[4] - 11*x[6] + 3.5*x[7] + x[8] + 1.5*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
