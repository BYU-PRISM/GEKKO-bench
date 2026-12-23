"""rastrigin4_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: rastrigin4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       rastrigin4_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1.057881622516426, lb=-5.12, ub=5.12))
    x.append(m.Var(-0.46825333976041783, lb=-5.12, ub=5.12))
    x.append(m.Var(-0.17849761831585198, lb=-5.12, ub=5.12))
    x.append(m.Var(-3.0698366110160213, lb=-5.12, ub=5.12))
    m.Minimize(x[0]**2 - 10*m.cos(6.283185307179586*x[0]) + x[1]**2 - 10*m.cos(6.283185307179586*x[1]) + x[2]**2
        - 10*m.cos(6.283185307179586*x[2]) + x[3]**2 - 10*m.cos(6.283185307179586*x[3]) + 40)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
