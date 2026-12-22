"""rastrigin_t_n10_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: rastrigin
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       rastrigin_t_n10_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.9923919173407203, lb=-5.12, ub=5.12))
    x.append(m.Var(0.5094865885906232, lb=-5.12, ub=5.12))
    x.append(m.Var(-2.5166866307860007, lb=-5.12, ub=5.12))
    x.append(m.Var(3.7221578321530933, lb=-5.12, ub=5.12))
    x.append(m.Var(-2.3474776520391756, lb=-5.12, ub=5.12))
    x.append(m.Var(-5.064873562372903, lb=-5.12, ub=5.12))
    x.append(m.Var(-4.60874873355196, lb=-5.12, ub=5.12))
    x.append(m.Var(-2.592717014303379, lb=-5.12, ub=5.12))
    x.append(m.Var(4.095812099529355, lb=-5.12, ub=5.12))
    x.append(m.Var(0.7204896263894147, lb=-5.12, ub=5.12))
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
