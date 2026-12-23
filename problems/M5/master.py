"""master

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  4 variables (3 integer), 1 equation, 1 slack
Model:        3 variables, 1 constraint (0 equalities), 6 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    2100.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       master.lp
Also in:      M5/master-mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[0] + x[1] + x[2] >= 2)
    m.Minimize(1000*x[0] + 1200*x[1] + 1100*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
