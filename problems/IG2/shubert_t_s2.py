"""shubert_t_s2

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: shubert
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    -186.730908831, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       shubert_t_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-9.981561779174966, lb=-19.043, ub=-3.424))
    x.append(m.Var(-4.592780863383509, lb=-9.7, ub=5.564))
    m.Minimize((m.cos(2*x[0] - 4.11) + 2*m.cos(3*x[0] - 5.665000000000001) + 3*m.cos(4*x[0] - 7.220000000000001)
        + 4*m.cos(5*x[0] - 8.775) + 5*m.cos(6*x[0] - 10.330000000000002))*(m.cos(2*x[1] + 7.558) + 2*m.cos(3*x[1] + 11.837) + 3*m.cos(4*x[1] + 16.116) + 4*m.cos(5*x[1] + 20.395)
        + 5*m.cos(6*x[1] + 24.674)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
