"""g06_s1

Set:          IG1, Multimodal test functions
Application:  global optimization test function: g06
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints
Reference:    -6961.81387558, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       g06_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(27.81629599160485, lb=13, ub=100))
    x.append(m.Var(75.81734398476414, lb=0, ub=100))
    m.Equation(-(x[0] - 5)**2 - (x[1] - 5)**2 <= -100)
    m.Equation((x[0] - 6)**2 + (x[1] - 5)**2 <= 82.81)
    m.Minimize((x[0] - 10)**3 + (x[1] - 20)**3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
