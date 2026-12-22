"""st_e11

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 0 slacks
Model:        3 variables, 2 constraints (2 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; functions: powers
Reference:    189.3116297, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e11.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=34))
    x.append(m.Var(0, lb=0, ub=300))
    x.append(m.Var(0, lb=0, ub=17))
    m.Equation(600*x[0] - x[0]*x[1] - 50*x[1] == -5000)
    m.Equation(50*x[1] + 600*x[2] == 15000)
    m.Minimize(35*x[0]**0.6 + 35*x[2]**0.6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
