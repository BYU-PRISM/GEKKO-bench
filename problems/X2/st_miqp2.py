"""st_miqp2

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  7 variables (4 integer), 3 equations, 3 slacks
Model:        4 variables, 3 constraints (0 equalities), 8 linear or quadratic nonzeros
Features:     convex; pure binary and integer; inequality constraints only
Reference:    2.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_miqp2.nl
Also in:      X1/st_miqp2, X3/st_miqp2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=10000000000, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(x[0] - 10*x[2] <= 0)
    m.Equation(x[1] - 20*x[3] <= 0)
    m.Equation(x[0] + x[1] >= 5)
    m.Minimize(4*x[2] + 5*x[3] + 4*(x[0]*x[0]) - 3*x[0] + 2*(x[1]*x[1]) - 10*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
