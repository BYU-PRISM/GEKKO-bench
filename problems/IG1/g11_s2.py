"""g11_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: g11
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    0.75, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       g11_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.08707288866521212, lb=-1, ub=1))
    x.append(m.Var(0.49550224105780805, lb=-1, ub=1))
    m.Equation(x[1] - x[0]**2 == 0)
    m.Minimize(x[0]**2 + (x[1] - 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
