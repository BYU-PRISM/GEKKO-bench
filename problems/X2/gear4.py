"""gear4

Set:          X2, MINLPLib
Application:  Gear Train Design
Type:         MINLP, minimize
Solver size:  6 variables (4 integer), 1 equation, 0 slacks
Model:        6 variables, 1 constraint (1 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; equality constraints only; nonlinear constraints; functions: division
Reference:    1.643428474, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       gear4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(12, lb=12, ub=60, integer=integer) for _ in range(4)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    m.Equation(x[5] - x[4] - 1000000*(x[0]*x[1])/(x[2]*x[3]) == -144279.32477276)
    m.Minimize(x[4] + x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
