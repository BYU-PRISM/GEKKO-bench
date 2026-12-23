"""smalllp

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  5 variables (0 integer), 3 equations, 2 slacks
Model:        3 variables, 3 constraints (1 equalities), 9 linear or quadratic nonzeros
Reference:    54.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       smalllp.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=4))
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=0))
    m.Equation(x[0] + x[1] <= 5)
    m.Equation(x[0] + x[2] >= 10)
    m.Equation(x[2] - x[1] == 7)
    m.Minimize(x[0] + 4*x[1] + 9*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
