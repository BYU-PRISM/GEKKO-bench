"""multi-zone-sub1

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  6 variables (1 integer), 2 equations, 2 slacks
Model:        4 variables, 2 constraints (0 equalities), 7 linear or quadratic nonzeros
Features:     mixed binary; inequality constraints only
Reference:    250.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       multi-zone-sub1.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    m.Equation(x[0] + x[1] >= 50)
    m.Equation(x[0] + x[2] - 100*x[3] <= 0)
    m.Minimize(5*x[0] + 8*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
