"""3512-solve-error

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  10 variables (0 integer), 7 equations, 0 slacks
Model:        10 variables, 7 constraints (7 equalities), 29 linear or quadratic nonzeros
Features:     equality constraints only
Reference:    -499999991.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3512-solve-error.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=1000000000))
    x.append(m.Var(0, lb=0, ub=500000000))
    x.append(m.Var(0, lb=0, ub=1000))
    x.append(m.Var(0, lb=0, ub=1000000000))
    x.append(m.Var(0, lb=0, ub=1000))
    x.append(m.Var(0, lb=0, ub=500000))
    x.append(m.Var(0, lb=0, ub=1000000))
    x.append(m.Var(0, lb=0, ub=1000000000))
    x.append(m.Var(0, lb=0, ub=1000000))
    x.append(m.Var(0, lb=0, ub=500000000))
    m.Equation(x[9] - x[0] - x[3] == 0)
    m.Equation(x[4] - x[5] == -1)
    m.Equation(x[1] - x[4] - x[6] == -1)
    m.Equation(x[3] + x[7] - x[9] == 0)
    m.Equation(x[5] - x[1] - x[8] == 1)
    m.Equation(x[2] + x[6] + x[8] == 1)
    m.Equation(x[0] - x[2] - x[7] == 0)
    m.Minimize(10*x[5] - 555720215*x[0] - 10*x[2] - 16723359*x[3] - x[4] + 100*x[6] + 538996856*x[7] - 10*x[8]
        + 16723358*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
