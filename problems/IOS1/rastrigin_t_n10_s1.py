"""rastrigin_t_n10_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: rastrigin
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       rastrigin_t_n10_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-3.1675630661791763, lb=-5.12, ub=5.12))
    x.append(m.Var(-1.5906653825318258, lb=-5.12, ub=5.12))
    x.append(m.Var(-1.288084580898353, lb=-5.12, ub=5.12))
    x.append(m.Var(-5.095681371700253, lb=-5.12, ub=5.12))
    x.append(m.Var(0.5991921311902466, lb=-5.12, ub=5.12))
    x.append(m.Var(-3.663203010642702, lb=-5.12, ub=5.12))
    x.append(m.Var(2.3700526848741426, lb=-5.12, ub=5.12))
    x.append(m.Var(-2.433577901801425, lb=-5.12, ub=5.12))
    x.append(m.Var(-2.581873317160447, lb=-5.12, ub=5.12))
    x.append(m.Var(-0.3399959052726329, lb=-5.12, ub=5.12))
    m.Minimize((x[0] - 1.3)**2 - 10*m.cos(6.283185307179586*(x[0] - 1.3)) + (x[1] + 2.1)**2
        - 10*m.cos(6.283185307179586*(x[1] + 2.1)) + (x[2] - 0.7)**2
        - 10*m.cos(6.283185307179586*(x[2] - 0.7)) + (x[3] - 2.6)**2
        - 10*m.cos(6.283185307179586*(x[3] - 2.6)) + (x[4] + 0.4)**2
        - 10*m.cos(6.283185307179586*(x[4] + 0.4)) + (x[5] - 3.1)**2
        - 10*m.cos(6.283185307179586*(x[5] - 3.1)) + (x[6] + 1.7)**2
        - 10*m.cos(6.283185307179586*(x[6] + 1.7)) + (x[7] - 0.2)**2
        - 10*m.cos(6.283185307179586*(x[7] - 0.2)) + (x[8] - 2.2)**2
        - 10*m.cos(6.283185307179586*(x[8] - 2.2)) + (x[9] + 3.3)**2
        - 10*m.cos(6.283185307179586*(x[9] + 3.3)) + 100)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
