"""mishra_bird_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: mishra bird
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; functions: exp
              trigonometric
Reference:    -106.7645367, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       mishra_bird_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-5.788631514682093, lb=-10, ub=0))
    x.append(m.Var(-3.7142936103541144, lb=-6.5, ub=0))
    m.Equation((x[0] + 5)**2 + (x[1] + 5)**2 <= 25)
    m.Minimize(m.sin(x[1])*m.exp((1 - m.cos(x[0]))**2) + m.cos(x[0])*m.exp((1 - m.sin(x[1]))**2) + (x[0] - x[1])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
