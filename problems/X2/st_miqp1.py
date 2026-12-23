"""st_miqp1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  6 variables (5 integer), 1 equation, 1 slack
Model:        5 variables, 1 constraint (0 equalities), 5 linear or quadratic nonzeros
Features:     convex; pure binary; inequality constraints only
Reference:    281.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_miqp1.nl
Also in:      X1/st_miqp1, X3/st_miqp1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    m.Equation(20*x[0] + 12*x[1] + 11*x[2] + 7*x[3] + 4*x[4] >= 40)
    m.Minimize(50*(x[0]*x[0]) + 42*x[0] + 50*(x[1]*x[1]) + 44*x[1] + 50*(x[2]*x[2]) + 45*x[2] + 50*(x[3]*x[3])
        + 47*x[3] + 50*(x[4]*x[4]) + 47.5*x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
