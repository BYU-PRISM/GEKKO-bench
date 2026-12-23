"""pointpack02

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, maximize
Solver size:  8 variables (0 integer), 3 equations, 3 slacks
Model:        5 variables, 3 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    1.999999994, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       pointpack02.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=0.5, ub=1))
    x += [m.Var(0, lb=0, ub=1) for _ in range(3)]
    x.append(m.Var(0))
    m.Equation(x[4] + 2*(x[0]*x[1]) - x[0]*x[0] - x[1]*x[1] - x[2]*x[2] + 2*(x[2]*x[3]) - x[3]*x[3] <= 0)
    m.Equation(x[3] - x[2] <= 0)
    m.Equation(x[1] - x[0] <= 0)
    m.Maximize(x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
