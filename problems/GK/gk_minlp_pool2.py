"""gk_minlp_pool2

Set:          GK, Gekko models written for solver development
Application:  2-component pooling instance with bilinear quality balance
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 2 equations, 0 slacks
Model:        3 variables, 2 constraints (2 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    1.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_minlp_pool2.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0, ub=2) for _ in range(2)]
    x.append(m.Var(0.5, lb=0, ub=1))
    m.Equation(x[0] + x[1] == 2)
    m.Equation(0.6*x[0] + 0.2*x[1] - x[2]*x[0] - x[2]*x[1] == 0)
    m.Minimize(x[0] + 0.5*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
