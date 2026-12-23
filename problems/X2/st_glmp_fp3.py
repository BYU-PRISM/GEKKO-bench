"""st_glmp_fp3

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  10 variables (0 integer), 8 equations, 6 slacks
Model:        4 variables, 8 constraints (2 equalities), 18 linear or quadratic nonzeros
Features:     nonconvex
Reference:    -12.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_glmp_fp3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=-10, ub=1))
    x.append(m.Var(0, lb=-10, ub=10))
    m.Equation(2*x[2] + x[3] <= 2)
    m.Equation(x[2] + x[3] <= 2)
    m.Equation(x[3] - 4*x[2] <= 12)
    m.Equation(-(2*x[2]) - x[3] <= 6)
    m.Equation(-x[2] - 2*x[3] <= 6)
    m.Equation(x[2] - x[3] <= 3)
    m.Equation(x[2] - x[0] + x[3] == 0)
    m.Equation(x[2] - x[1] - x[3] == 0)
    m.Minimize(x[0]*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
