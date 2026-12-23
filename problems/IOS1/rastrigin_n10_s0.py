"""rastrigin_n10_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: rastrigin
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       rastrigin_n10_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(4.09466210819945, lb=-5.12, ub=5.12))
    x.append(m.Var(-3.11084903539823, lb=-5.12, ub=5.12))
    x.append(m.Var(-0.3614621247852643, lb=-5.12, ub=5.12))
    x.append(m.Var(-1.3704805599362704, lb=-5.12, ub=5.12))
    x.append(m.Var(-1.7259648266213903, lb=-5.12, ub=5.12))
    x.append(m.Var(0.034845427464846424, lb=-5.12, ub=5.12))
    x.append(m.Var(-4.133697810416429, lb=-5.12, ub=5.12))
    x.append(m.Var(-4.429618813609044, lb=-5.12, ub=5.12))
    x.append(m.Var(3.8798972244162906, lb=-5.12, ub=5.12))
    x.append(m.Var(3.5487109525083467, lb=-5.12, ub=5.12))
    m.Minimize(x[0]**2 - 10*m.cos(6.283185307179586*x[0]) + x[1]**2 - 10*m.cos(6.283185307179586*x[1]) + x[2]**2
        - 10*m.cos(6.283185307179586*x[2]) + x[3]**2 - 10*m.cos(6.283185307179586*x[3]) + x[4]**2
        - 10*m.cos(6.283185307179586*x[4]) + x[5]**2 - 10*m.cos(6.283185307179586*x[5]) + x[6]**2
        - 10*m.cos(6.283185307179586*x[6]) + x[7]**2 - 10*m.cos(6.283185307179586*x[7]) + x[8]**2
        - 10*m.cos(6.283185307179586*x[8]) + x[9]**2 - 10*m.cos(6.283185307179586*x[9]) + 100)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
