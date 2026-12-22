"""gk_proc_nlp_scaled

Set:          GK, Gekko models written for solver development
Application:  badly scaled process-style NLP
Type:         QP, minimize
Solver size:  3 variables (0 integer), 2 equations, 1 slack
Model:        2 variables, 2 constraints (1 equalities), 0 linear or quadratic nonzeros
Features:     convex
Reference:    0.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_proc_nlp_scaled.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(300, lb=200, ub=600))
    x.append(m.Var(0.001, lb=0, ub=0.01))
    m.Equation(0.001*x[0] + 1000000*x[1] == 2000.4)
    m.Equation(1000*x[1] <= 4)
    m.Minimize(1e-06*(x[0] - 400)**2 + 1000000*(x[1] - 0.002)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
