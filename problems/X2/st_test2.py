"""st_test2

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  8 variables (6 integer), 2 equations, 2 slacks
Model:        6 variables, 2 constraints (0 equalities), 9 linear or quadratic nonzeros
Features:     convex; pure binary and integer; inequality constraints only
Reference:    -9.25, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_test2.nl
Also in:      X1/st_test2, X3/st_test2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=1000000000000000.0, integer=integer))
    m.Equation(6*x[0] + 3*x[1] + 3*x[2] + 2*x[3] + x[4] <= 6.5)
    m.Equation(10*x[0] + 10*x[2] + x[5] <= 20)
    m.Minimize(10*x[5] + 0.5*(x[0]*x[0]) + 10.5*x[0] + 0.25*(x[1]*x[1]) - 7.5*x[1] + 1.5*(x[2]*x[2]) - 3.5*x[2]
        + 0.5*(x[3]*x[3]) + 2.5*x[3] + 0.5*(x[4]*x[4]) - 1.5*x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
