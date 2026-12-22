"""st_test4

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  11 variables (6 integer), 5 equations, 5 slacks
Model:        6 variables, 5 constraints (0 equalities), 34 linear or quadratic nonzeros
Features:     convex; pure binary and integer; inequality constraints only
Reference:    -7.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_test4.nl
Also in:      X3/st_test4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=1000000000000000.0, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1000000000000000.0, integer=integer) for _ in range(2)]
    m.Equation(x[0] + 5*x[1] + x[2] + 3*x[3] + 2*x[4] + 8*x[5] <= 16)
    m.Equation(2*x[2] - 8*x[0] - x[1] + 4*x[3] - 4*x[4] - 2*x[5] <= -1)
    m.Equation(2*x[0] - 4*x[1] - 3*x[2] - x[3] + 0.5*x[4] + 0.2*x[5] <= 24)
    m.Equation(0.2*x[0] + 2*x[1] - 4*x[2] + 2*x[3] + 2*x[4] + 0.1*x[5] <= 12)
    m.Equation(3*x[1] - 0.1*x[0] + 5*x[2] - 5*x[3] - 0.5*x[4] + 2*x[5] <= 3)
    m.Minimize(3*x[2] - 2*x[3] - x[4] - 2*x[5] + 0.5*(x[0]*x[0]) + 6.5*x[0] + 7*(x[1]*x[1]) - x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
