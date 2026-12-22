"""griewank_n10_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: griewank
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       griewank_n10_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(162.7362189758021, lb=-600, ub=600))
    x.append(m.Var(219.67841584022767, lb=-600, ub=600))
    x.append(m.Var(335.1508630208257, lb=-600, ub=600))
    x.append(m.Var(-414.23140395234105, lb=-600, ub=600))
    x.append(m.Var(523.8849868343484, lb=-600, ub=600))
    x.append(m.Var(-87.04725673114717, lb=-600, ub=600))
    x.append(m.Var(-317.1189835106248, lb=-600, ub=600))
    x.append(m.Var(-495.1706673569937, lb=-600, ub=600))
    x.append(m.Var(-70.72138777289592, lb=-600, ub=600))
    x.append(m.Var(-289.1036122931113, lb=-600, ub=600))
    m.Minimize(0.00025*(x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2 + x[4]**2 + x[5]**2 + x[6]**2 + x[7]**2 + x[8]**2 + x[9]**2)
        - m.cos(x[0])*m.cos(0.7071067811865475*x[1])*m.cos(0.5773502691896258*x[2])*m.cos(0.5*x[3])*m.cos(0.4472135954999579*x[4])*m.cos(0.4082482904638631*x[5])*m.cos(0.3779644730092272*x[6])*m.cos(0.35355339059327373*x[7])*m.cos(0.3333333333333333*x[8])*m.cos(0.31622776601683794*x[9]) + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
