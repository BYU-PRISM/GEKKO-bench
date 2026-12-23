"""nvs15

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MIQP, minimize
Solver size:  4 variables (3 integer), 1 equation, 1 slack
Model:        3 variables, 1 constraint (0 equalities), 3 linear or quadratic nonzeros
Features:     convex; pure integer; inequality constraints only
Reference:    1.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs15.nl
Also in:      X1/nvs15, X3/nvs15
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(100, lb=0, ub=200, integer=integer) for _ in range(3)]
    m.Equation(-x[0] - x[1] - 2*x[2] >= -3)
    m.Minimize(2*x[0]**2 - 8*x[0] + 2*x[1]**2 - 6*x[1] + x[2]**2 - 4*x[2] + 2*(x[0]*x[1]) + 2*(x[0]*x[2]) + 9)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
