"""oaer

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  13 variables (3 integer), 7 equations, 4 slacks
Model:        9 variables, 7 constraints (3 equalities), 23 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; nonlinear constraints; functions: log
Reference:    -1.923098514, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       oaer.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[3] - m.log(x[0] + 1) == 0)
    m.Equation(x[4] - 1.2*m.log(x[1] + 1) == 0)
    m.Equation(x[5] - 0.9*x[2] - 0.9*x[3] - 0.9*x[4] == 0)
    m.Equation(x[5] - x[6] <= 0)
    m.Equation(x[3] - 1.111111*x[7] <= 0)
    m.Equation(x[4] - 1.111111*x[8] <= 0)
    m.Equation(x[7] + x[8] <= 1)
    m.Minimize(1.8*x[0] + 1.8*x[1] + 7*x[2] + x[3] + 1.2*x[4] - 11*x[5] + 3.5*x[6] + x[7] + 1.5*x[8])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
