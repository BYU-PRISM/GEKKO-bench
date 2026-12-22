"""mathopt5_5

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  1 variable (0 integer), 0 equations, 0 slacks
Model:        1 variable, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -14.83795003, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       mathopt5_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(5, lb=-10, ub=10))
    m.Minimize(m.sin(2*x[0] + 1) + 2*m.sin(3*x[0] + 2) + 3*m.sin(4*x[0] + 3) + 4*m.sin(5*x[0] + 4)
        + 5*m.sin(6*x[0] + 5))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
