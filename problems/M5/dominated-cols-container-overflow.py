"""dominated-cols-container-overflow

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  23 variables (12 integer), 13 equations, 11 slacks
Model:        12 variables, 13 constraints (2 equalities), 41 linear or quadratic nonzeros
Features:     pure binary
Reference:    2.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       dominated-cols-container-overflow.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(200*x[0] + 100*x[1] + 200*x[2] + 100*x[3] <= 300.000001)
    m.Equation(200*x[0] + 100*x[1] + 200*x[2] + 100*x[3] <= 300.000001)
    m.Equation(200*x[0] + 100*x[1] <= 100.000001)
    m.Equation(200*x[0] + 100*x[1] <= 100.000001)
    m.Equation(x[9] + x[10] + x[11] == 1)
    m.Equation(x[5] + x[6] + x[7] + x[8] == 1)
    m.Equation(x[10] - x[2] <= 0)
    m.Equation(x[7] - x[2] <= 0)
    m.Equation(x[9] - x[0] <= 0)
    m.Equation(x[6] - x[1] <= 0)
    m.Equation(x[5] - x[0] <= 0)
    m.Equation(x[11] - x[4] <= 0)
    m.Equation(x[8] - x[4] <= 0)
    m.Minimize(x[0] + x[1] - x[2] - x[3] + 2000*x[5] + 2000*x[7] + 20000*x[8] + 40000*x[11] + 2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
