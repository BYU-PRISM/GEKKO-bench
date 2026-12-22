"""bohachevsky1_t_s0

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: bohachevsky1
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       bohachevsky1_t_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.7579999999999996, lb=-6.924, ub=8.44))
    x.append(m.Var(-4.254, lb=-10.872, ub=2.364))
    m.Minimize((x[0] + 4.264)**2 + 2*(x[1] + 0.845)**2 - 0.3*m.cos(9.42477796076938*(x[0] + 4.264))
        - 0.4*m.cos(12.566370614359172*(x[1] + 0.845)) + 0.7)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
