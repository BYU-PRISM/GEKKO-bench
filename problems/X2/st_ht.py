"""st_ht

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  5 variables (0 integer), 3 equations, 3 slacks
Model:        2 variables, 3 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -1.6, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_ht.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2))
    m.Equation(x[1] - 2*x[0] <= 1)
    m.Equation(x[0] + x[1] <= 4)
    m.Equation(0.5*x[0] - x[1] <= 1)
    m.Minimize(2.4*x[0] - x[0]**2 - x[1]**2 + 1.2*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
