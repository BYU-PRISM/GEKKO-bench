"""st_e06

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 3 equations, 0 slacks
Model:        3 variables, 3 constraints (3 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); nonlinear constraints
Reference:    0.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e06.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=12.5))
    x.append(m.Var(0, lb=0, ub=37.5))
    x.append(m.Var(0, lb=0, ub=50))
    m.Equation(x[2]*x[2] - 0.000169*(x[1]**3*x[0]) == 0)
    m.Equation(x[0] + x[1] + x[2] == 50)
    m.Equation(x[1] - 3*x[0] == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
