"""st_e41

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 2 equations, 2 slacks
Model:        4 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; nonlinear constraints; functions: powers
Reference:    641.8235623, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e41.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0.5, ub=1) for _ in range(4)]
    m.Equation((1 - x[0])**2*x[2]*(1 - x[3])**2 + (1 - (1 - (1 - x[0])*(1 - x[3]))*x[1])**2*(1 - x[2]) <= 0.1)
    m.Equation(-((1 - x[0])**2*x[2]*(1 - x[3])**2) - (1 - (1 - (1 - x[0])*(1 - x[3]))*x[1])**2*(1 - x[2]) <= 0)
    m.Minimize(200*x[0]**0.6 + 200*x[1]**0.6 + 200*x[2]**0.6 + 300*x[3]**0.6)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
