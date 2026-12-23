"""st_e22

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  7 variables (0 integer), 5 equations, 5 slacks
Model:        2 variables, 5 constraints (0 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -85.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e22.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=8))
    x.append(m.Var(0, lb=0, ub=4))
    m.Equation(x[0] + x[1] <= 10)
    m.Equation(x[0] + 5*x[1] <= 22)
    m.Equation(2*x[1] - 3*x[0] <= 2)
    m.Equation(-x[0] - 4*x[1] <= -4)
    m.Equation(x[0] - 2*x[1] <= 4)
    m.Minimize(-(4*x[1]**2) - x[0]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
