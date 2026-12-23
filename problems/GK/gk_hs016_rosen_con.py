"""gk_hs016_rosen_con

Set:          GK, Gekko models written for solver development
Application:  Rosenbrock with quadratic equality
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 1 equation, 0 slacks
Model:        2 variables, 1 constraint (1 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints
Reference:    0.0, optimal (model author (HiGHS or exact value))
Checked:      model equals the source; same answer
Source:       gk_hs016_rosen_con.apm
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=-1, ub=1))
    x.append(m.Var(0, lb=-2, ub=2))
    m.Equation(x[0] + x[1]**2 == 2)
    m.Minimize(100*(x[1] - x[0]**2)**2 + (1 - x[0])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
