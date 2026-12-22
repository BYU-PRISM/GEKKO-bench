"""silly-names

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  6 variables (0 integer), 1 equation, 1 slack
Model:        5 variables, 1 constraint (0 equalities), 10 linear or quadratic nonzeros
Features:     inequality constraints only
Reference:    -1.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       silly-names.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] >= -1)
    m.Minimize(-x[0] - x[1] - x[2] - x[3] - x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
