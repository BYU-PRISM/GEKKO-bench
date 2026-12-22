"""easom_t_L10_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: easom
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp trigonometric
Reference:    -1.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       easom_t_L10_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-6.5348923271579835, lb=-10, ub=10))
    x.append(m.Var(5.810033970490293, lb=-10, ub=10))
    m.Minimize(-(m.cos(x[0] + 4.4)*m.cos(x[1] - 2.3)*m.exp(-(x[0] + 1.2584073464102072)**2 - (x[1] - 5.441592653589793)**2)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
