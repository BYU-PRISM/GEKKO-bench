"""1451

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  12 variables (1 integer), 11 equations, 11 slacks
Model:        1 variable, 11 constraints (0 equalities), 12 linear or quadratic nonzeros
Features:     pure integer; inequality constraints only
Reference:    9.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       1451.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, integer=integer))
    m.Equation(x[0] >= -1)
    m.Equation(x[0] >= 0)
    m.Equation(x[0] >= 1)
    m.Equation(x[0] >= 2)
    m.Equation(x[0] >= 3)
    m.Equation(x[0] >= 4)
    m.Equation(x[0] >= 5)
    m.Equation(x[0] >= 6)
    m.Equation(x[0] >= 7)
    m.Equation(x[0] >= 8)
    m.Equation(x[0] >= 9)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
