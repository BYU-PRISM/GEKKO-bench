"""st_test3

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  23 variables (13 integer), 10 equations, 10 slacks
Model:        13 variables, 10 constraints (0 equalities), 36 linear or quadratic nonzeros
Features:     convex; pure binary and integer; inequality constraints only
Reference:    -7.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_test3.nl
Also in:      X3/st_test3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=1000000000000000.0, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1000000000000000.0, integer=integer) for _ in range(2)]
    m.Equation(2*x[0] + 2*x[1] + x[4] + x[11] <= 10)
    m.Equation(2*x[0] + 2*x[2] + x[4] + x[12] <= 10)
    m.Equation(2*x[1] + 2*x[2] + x[11] + x[12] <= 10)
    m.Equation(x[4] - 8*x[0] <= 0)
    m.Equation(x[11] - 8*x[1] <= 0)
    m.Equation(x[12] - 8*x[2] <= 0)
    m.Equation(x[4] - 2*x[3] - x[5] <= 0)
    m.Equation(x[11] - 2*x[6] - x[7] <= 0)
    m.Equation(x[12] - 2*x[8] - x[9] <= 0)
    m.Equation(x[10] <= 1)
    m.Minimize(x[6] - x[5] - x[7] - x[8] - x[9] - x[10] - x[11] - x[12] + 5*(x[0]*x[0]) + 5*x[0] + 5*(x[1]*x[1])
        - 5*x[1] + 5*(x[2]*x[2]) + 5*x[2] + 5*(x[3]*x[3]) + 5*x[3] + 9*(x[4]*x[4]) - x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
