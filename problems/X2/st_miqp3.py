"""st_miqp3

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  3 variables (2 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 3 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only
Reference:    -6.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_miqp3.nl
Also in:      X1/st_miqp3, X3/st_miqp3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=3, integer=integer))
    x.append(m.Var(0, lb=0, ub=1000000000000000.0, integer=integer))
    m.Equation(x[1] - 4*x[0] <= 0)
    m.Minimize(6*(x[0]*x[0]) - 3*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
