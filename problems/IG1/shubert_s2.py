"""shubert_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: shubert
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -186.730908831, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       shubert_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6.864313833851472, lb=-10, ub=10))
    x.append(m.Var(7.270570571125628, lb=-10, ub=10))
    m.Minimize((m.cos(2*x[0] + 1) + 2*m.cos(3*x[0] + 2) + 3*m.cos(4*x[0] + 3) + 4*m.cos(5*x[0] + 4)
        + 5*m.cos(6*x[0] + 5))*(m.cos(2*x[1] + 1) + 2*m.cos(3*x[1] + 2) + 3*m.cos(4*x[1] + 3) + 4*m.cos(5*x[1] + 4)
        + 5*m.cos(6*x[1] + 5)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
