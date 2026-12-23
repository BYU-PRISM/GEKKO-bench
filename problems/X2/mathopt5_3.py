"""mathopt5_3

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  1 variable (0 integer), 0 equations, 0 slacks
Model:        1 variable, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; bounds only; functions: trigonometric
Reference:    -1.616424928, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       mathopt5_3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3, lb=0, ub=10))
    m.Minimize(m.sin(x[0])*(m.cos(x[0]) - m.sin(x[0]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
