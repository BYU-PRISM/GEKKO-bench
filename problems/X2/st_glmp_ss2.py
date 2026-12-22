"""st_glmp_ss2

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  10 variables (0 integer), 8 equations, 5 slacks
Model:        5 variables, 8 constraints (3 equalities), 19 linear or quadratic nonzeros
Features:     nonconvex
Reference:    2.999999997, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_glmp_ss2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=7))
    x.append(m.Var(0, lb=0, ub=6))
    x.append(m.Var(0))
    m.Equation(x[2] - 2*x[3] <= 100)
    m.Equation(-x[2] - 2*x[3] <= 100)
    m.Equation(2*x[3] - x[2] >= 5)
    m.Equation(2*x[3] - x[2] <= 8)
    m.Equation(x[2] + 2*x[3] <= 12)
    m.Equation(x[2] - x[4] == 0)
    m.Equation(2*x[2] - x[0] - 3*x[3] == -13)
    m.Equation(x[2] - x[1] + x[3] == 1)
    m.Minimize(x[4] + x[0]*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
