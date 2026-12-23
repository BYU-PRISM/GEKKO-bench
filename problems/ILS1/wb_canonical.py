"""wb_canonical

Set:          ILS1, Line-search stress problems
Application:  Wachter-Biegler example, line-search failure of interior point methods
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 0 slacks
Model:        3 variables, 2 constraints (2 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    1.0, optimal (closed-form optimum)
Checked:      model equals the source; not solved in the time limit
Source:       wb_canonical.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2))
    x.append(m.Var(3, lb=0))
    x.append(m.Var(1, lb=0))
    m.Equation(x[0]**2 - x[1] == 1)
    m.Equation(x[0] - x[2] == 0.5)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
