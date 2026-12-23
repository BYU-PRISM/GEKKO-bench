"""maratos_far

Set:          ILS1, Line-search stress problems
Application:  Maratos effect
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.0, optimal (closed-form optimum)
Checked:      model equals the source; same answer
Source:       maratos_far.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.0707372016677029))
    x.append(m.Var(0.9974949866040544))
    m.Equation(x[0]**2 + x[1]**2 == 1)
    m.Minimize(2*(x[0]**2 + x[1]**2) - x[0] - 2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
