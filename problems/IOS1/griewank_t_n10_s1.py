"""griewank_t_n10_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: griewank
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       griewank_t_n10_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-207.14748266419878, lb=-600, ub=600))
    x.append(m.Var(417.0508668002874, lb=-600, ub=600))
    x.append(m.Var(-286.28322058380104, lb=-600, ub=600))
    x.append(m.Var(318.6448589507917, lb=-600, ub=600))
    x.append(m.Var(-367.9413588449817, lb=-600, ub=600))
    x.append(m.Var(131.76468739310133, lb=-600, ub=600))
    x.append(m.Var(196.97491970261672, lb=-600, ub=600))
    x.append(m.Var(147.75077353307609, lb=-600, ub=600))
    x.append(m.Var(-174.63371038171988, lb=-600, ub=600))
    x.append(m.Var(374.17486003727026, lb=-600, ub=600))
    m.Minimize(0.00025*((x[0] - 137)**2 + (x[1] + 211)**2 + (x[2] - 58)**2 + (x[3] - 302)**2 + (x[4] + 44)**2 + (x[5] - 91)**2
        + (x[6] + 260)**2 + (x[7] - 17)**2 + (x[8] - 229)**2 + (x[9] + 330)**2)
        - m.cos(x[0] - 137)*m.cos(0.7071067811865475*(x[1] + 211))*m.cos(0.5773502691896258*(x[2] - 58))*m.cos(0.5*(x[3] - 302))*m.cos(0.4472135954999579*(x[4] + 44))*m.cos(0.4082482904638631*(x[5] - 91))*m.cos(0.3779644730092272*(x[6] + 260))*m.cos(0.35355339059327373*(x[7] - 17))*m.cos(0.3333333333333333*(x[8] - 229))*m.cos(0.31622776601683794*(x[9] + 330)) + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
