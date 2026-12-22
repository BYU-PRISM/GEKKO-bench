"""3047

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  6 variables (0 integer), 3 equations, 2 slacks
Model:        4 variables, 3 constraints (1 equalities), 13 linear or quadratic nonzeros
Reference:    20000.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3047.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=1000))
    x.append(m.Var(0, lb=0, ub=3000))
    x.append(m.Var(0, lb=0, ub=2000))
    x.append(m.Var(0, lb=0, ub=2600))
    m.Equation(8*x[0] + 4*x[1] + 7*x[2] + 7*x[3] == 25200)
    m.Equation(28*x[0] + 39*x[1] - 63*x[2] - 13*x[3] <= 3200)
    m.Equation(21*x[1] - 8*x[0] - 7*x[2] + 43*x[3] <= 4800)
    m.Minimize(25*x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
