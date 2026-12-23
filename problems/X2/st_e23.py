"""st_e23

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -1.083333333, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e23.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    m.Equation(8*x[1] - 6*x[0] <= 3)
    m.Equation(3*x[0] - x[1] <= 3)
    m.Minimize(x[0]*x[1] - x[0] - x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
