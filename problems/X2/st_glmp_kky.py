"""st_glmp_kky

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  15 variables (0 integer), 13 equations, 8 slacks
Model:        7 variables, 13 constraints (5 equalities), 32 linear or quadratic nonzeros
Features:     nonconvex
Reference:    -2.5, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_glmp_kky.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0))
    m.Equation(8*x[5] - 5*x[4] <= 24)
    m.Equation(-(5*x[4]) - 8*x[5] <= 100)
    m.Equation(3*x[5] - 6*x[4] <= 100)
    m.Equation(-(4*x[4]) - 5*x[5] <= -10)
    m.Equation(5*x[4] - 8*x[5] <= 100)
    m.Equation(5*x[4] + 8*x[5] <= 44)
    m.Equation(6*x[4] - 3*x[5] <= 15)
    m.Equation(4*x[4] + 5*x[5] <= 100)
    m.Equation(3*x[4] - 4*x[5] - x[6] == 0)
    m.Equation(x[4] - x[0] + 2*x[5] == 1.5)
    m.Equation(2*x[4] - x[1] - x[5] == -4)
    m.Equation(x[4] - x[2] - 2*x[5] == -8.5)
    m.Equation(2*x[4] - x[3] + x[5] == 1)
    m.Minimize(x[6] + x[0]*x[1] + x[2]*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
