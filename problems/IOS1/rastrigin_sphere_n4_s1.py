"""rastrigin_sphere_n4_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: rastrigin
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 1 equation, 0 slacks
Model:        4 variables, 1 constraint (1 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions:
              trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       rastrigin_sphere_n4_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.7862024464380135, lb=-5.12, ub=5.12))
    x.append(m.Var(1.1600074018746884, lb=-5.12, ub=5.12))
    x.append(m.Var(4.338986817967748, lb=-5.12, ub=5.12))
    x.append(m.Var(-3.9602091899415885, lb=-5.12, ub=5.12))
    m.Equation((x[0] - 2.8)**2 + (x[1] + 3.1)**2 + (x[2] - 1.2)**2 + (x[3] - 4.6)**2 == 7.5)
    m.Minimize((x[0] - 1.3)**2 - 10*m.cos(6.283185307179586*(x[0] - 1.3)) + (x[1] + 2.1)**2
        - 10*m.cos(6.283185307179586*(x[1] + 2.1)) + (x[2] - 0.7)**2
        - 10*m.cos(6.283185307179586*(x[2] - 0.7)) + (x[3] - 2.6)**2
        - 10*m.cos(6.283185307179586*(x[3] - 2.6)) + 40)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
