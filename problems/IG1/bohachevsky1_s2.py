"""bohachevsky1_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: bohachevsky1
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       bohachevsky1_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(5.998283390274128, lb=-10, ub=10))
    x.append(m.Var(4.531429744918984, lb=-10, ub=10))
    m.Minimize(x[0]**2 + 2*x[1]**2 - 0.3*m.cos(9.42477796076938*x[0]) - 0.4*m.cos(12.566370614359172*x[1]) + 0.7)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
