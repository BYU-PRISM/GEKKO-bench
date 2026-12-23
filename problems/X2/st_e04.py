"""st_e04

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 1 slack
Model:        4 variables, 2 constraints (1 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: exp division powers
Reference:    5194.866244, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e04.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=15.1))
    x.append(m.Var(0, lb=0, ub=5371))
    x.append(m.Var(0, lb=-459.67, ub=80))
    x.append(m.Var(14.7, lb=14.7, ub=94.2))
    m.Equation(144*x[2] + x[1]*x[0] >= 11520)
    m.Equation(x[3] - m.exp(11.86 - 3950/(x[2] + 460)) == 0)
    m.Minimize(x[1] + 400*x[0]**0.9 + 22*(x[3] - 14.7)**1.2 + 1000)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
