"""easom_L100_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: easom
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp trigonometric
Reference:    -1.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       easom_L100_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(73.57886938810546, lb=-100, ub=100))
    x.append(m.Var(-11.118794235606629, lb=-100, ub=100))
    m.Minimize(-(m.cos(x[0])*m.cos(x[1])*m.exp(-(x[0] - 3.141592653589793)**2 - (x[1] - 3.141592653589793)**2)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
