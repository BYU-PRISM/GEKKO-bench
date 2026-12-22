"""st_e12

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 2 slacks
Model:        4 variables, 3 constraints (1 equalities), 9 linear or quadratic nonzeros
Features:     nonconvex; functions: powers
Reference:    -4.514201651, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e12.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=1))
    m.Equation(x[1] - 3*x[0] - 3*x[2] == 0)
    m.Equation(x[0] + 2*x[2] <= 4)
    m.Equation(x[1] + 2*x[3] <= 4)
    m.Minimize(3*x[3] - 4*x[2] + x[0]**0.6 + x[1]**0.6 - 6*x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
