"""st_e21

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 6 equations, 3 slacks
Model:        6 variables, 6 constraints (3 equalities), 17 linear or quadratic nonzeros
Features:     nonconvex; functions: powers
Reference:    -13.40190356, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e21.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=3))
    x += [m.Var(0, lb=0, ub=4) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=6))
    m.Equation(x[1] - 3*x[0] - 3*x[3] == 0)
    m.Equation(x[2] - 2*x[1] - 2*x[4] == 0)
    m.Equation(4*x[3] - x[5] == 0)
    m.Equation(x[0] + 2*x[3] <= 4)
    m.Equation(x[1] + x[4] <= 4)
    m.Equation(x[2] + x[5] <= 6)
    m.Minimize(2*x[3] + 5*x[4] - x[5] + x[0]**0.6 + x[1]**0.6 + x[2]**0.4 - 4*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
