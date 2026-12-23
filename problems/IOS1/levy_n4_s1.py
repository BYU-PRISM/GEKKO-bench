"""levy_n4_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: levy
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       levy_n4_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(8.827501723169785, lb=-10, ub=10))
    x.append(m.Var(-4.435897911594333, lb=-10, ub=10))
    x.append(m.Var(-1.6854555790429266, lb=-10, ub=10))
    x.append(m.Var(-0.9831338227876856, lb=-10, ub=10))
    m.Minimize((0.25*x[0] - 0.25)**2*(10*m.sin(0.7853981633974483*x[0] + 3.356194490192345)**2 + 1)
        + (0.25*x[1] - 0.25)**2*(10*m.sin(0.7853981633974483*x[1] + 3.356194490192345)**2 + 1)
        + (0.25*x[2] - 0.25)**2*(10*m.sin(0.7853981633974483*x[2] + 3.356194490192345)**2 + 1)
        + m.sin(3.141592653589793*(0.25*x[0] + 0.75))**2
        + (0.25*x[3] - 0.25)**2*(m.sin(6.283185307179586*(0.25*x[3] + 0.75))**2 + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
