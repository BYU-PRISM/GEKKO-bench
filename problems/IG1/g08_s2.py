"""g08_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: g08
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 2 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; functions:
              trigonometric division
Reference:    -0.095825041418, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       g08_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.2323985206212216, lb=0.1, ub=10))
    x.append(m.Var(3.832306497441004, lb=0, ub=10))
    m.Equation(x[0]**2 - x[1] <= -1)
    m.Equation((x[1] - 4)**2 - x[0] <= -1)
    m.Minimize((-(m.sin(6.283185307179586*x[0])**3*m.sin(6.283185307179586*x[1])))/(x[0]**3*(x[0] + x[1])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
