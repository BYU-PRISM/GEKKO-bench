"""st_e05

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 3 equations, 0 slacks
Model:        5 variables, 3 constraints (3 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    7049.249272, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e05.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=15834))
    x.append(m.Var(0, lb=0, ub=36250))
    x.append(m.Var(100, lb=100, ub=300))
    x.append(m.Var(100, lb=100, ub=400))
    x.append(m.Var(0, lb=0, ub=10000))
    m.Equation(100000*x[2] - 120*(x[0]*(300 - x[2])) == 10000000)
    m.Equation(100000*x[3] - 100000*x[2] - 80*(x[1]*(400 - x[3])) == 0)
    m.Equation(-(100000*x[3]) - 4000*x[4] == -50000000)
    m.Minimize(x[0] + x[1] + x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
