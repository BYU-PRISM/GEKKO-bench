"""st_glmp_fp2

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  11 variables (0 integer), 9 equations, 7 slacks
Model:        4 variables, 9 constraints (2 equalities), 20 linear or quadratic nonzeros
Features:     nonconvex
Reference:    7.344545418, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_glmp_fp2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=5))
    x.append(m.Var(0, lb=0, ub=10))
    m.Equation(2*x[2] + x[3] <= 14)
    m.Equation(x[2] + x[3] <= 10)
    m.Equation(1.44*x[2] + x[3] >= 4.89)
    m.Equation(x[3] - 1.58*x[2] <= 5.65)
    m.Equation(x[3] - 1.03*x[2] <= 5.93)
    m.Equation(x[2] + 2*x[3] >= 6)
    m.Equation(x[2] - x[3] <= 3)
    m.Equation(x[2] - x[0] + x[3] == 0)
    m.Equation(x[2] - x[1] - x[3] == -7)
    m.Minimize(x[0]*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
