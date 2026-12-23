"""dropwave_t_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: dropwave
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric sqrt division
Reference:    -1.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       dropwave_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(4.715986620966523, lb=-5.12, ub=5.12))
    x.append(m.Var(-1.2338937896625612, lb=-5.12, ub=5.12))
    m.Minimize((-m.cos(12*m.sqrt((x[0] - 1.3)**2 + (x[1] + 2.1)**2)) - 1)/(0.5*((x[0] - 1.3)**2 + (x[1] + 2.1)**2) + 2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
