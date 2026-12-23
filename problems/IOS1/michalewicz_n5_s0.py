"""michalewicz_n5_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: michalewicz
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 0 equations, 0 slacks
Model:        5 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -4.68765817909, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       michalewicz_n5_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.4874993772153184, lb=0, ub=3.141592653589793))
    x.append(m.Var(2.0894774902949806, lb=0, ub=3.141592653589793))
    x.append(m.Var(2.5852576138211387, lb=0, ub=3.141592653589793))
    x.append(m.Var(1.8717154725494456, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.7870605454113841, lb=0, ub=3.141592653589793))
    m.Minimize(-(m.sin(x[0])*m.sin(0.3183098861837907*x[0]**2)**20)
        - m.sin(x[1])*m.sin(0.6366197723675814*x[1]**2)**20
        - m.sin(x[2])*m.sin(0.954929658551372*x[2]**2)**20
        - m.sin(x[3])*m.sin(1.2732395447351628*x[3]**2)**20
        - m.sin(x[4])*m.sin(1.5915494309189535*x[4]**2)**20)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
