"""michalewicz_n10_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: michalewicz
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -9.66015171564, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       michalewicz_n10_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.785540113694095, lb=0, ub=3.141592653589793))
    x.append(m.Var(1.9377754463169206, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.2452906785445284, lb=0, ub=3.141592653589793))
    x.append(m.Var(1.1781137644568656, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.8976574490338788, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.18134328794102073, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.4548455052047788, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.558026261574929, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.02288164943713787, lb=0, ub=3.141592653589793))
    x.append(m.Var(0.37548494684902, lb=0, ub=3.141592653589793))
    m.Minimize(-(m.sin(x[0])*m.sin(0.3183098861837907*x[0]**2)**20)
        - m.sin(x[1])*m.sin(0.6366197723675814*x[1]**2)**20
        - m.sin(x[2])*m.sin(0.954929658551372*x[2]**2)**20
        - m.sin(x[3])*m.sin(1.2732395447351628*x[3]**2)**20
        - m.sin(x[4])*m.sin(1.5915494309189535*x[4]**2)**20
        - m.sin(x[5])*m.sin(1.909859317102744*x[5]**2)**20
        - m.sin(x[6])*m.sin(2.228169203286535*x[6]**2)**20
        - m.sin(x[7])*m.sin(2.5464790894703255*x[7]**2)**20
        - m.sin(x[8])*m.sin(2.864788975654116*x[8]**2)**20
        - m.sin(x[9])*m.sin(3.183098861837907*x[9]**2)**20)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
