"""st_e19

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -118.7048598, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e19.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=-8, ub=10))
    x.append(m.Var(0, lb=0, ub=10))
    m.Equation(x[1] - 2*x[0] - x[0]**2 <= -2)
    m.Equation(x[1] - x[0] <= 8)
    m.Minimize(x[0]**4 - 14*x[0]**2 + 24*x[0] - x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
