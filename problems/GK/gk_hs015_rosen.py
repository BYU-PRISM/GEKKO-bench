"""gk_hs015_rosen

Set:          GK, Gekko models written for solver development
Application:  Rosenbrock
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    0.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_hs015_rosen.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.2, lb=-1.2, ub=10))
    x.append(m.Var(1, lb=-2, ub=8))
    m.Minimize(100*(x[1] - x[0]**2)**2 + (1 - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
