"""3132

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  6 variables (0 integer), 5 equations, 0 slacks
Model:        6 variables, 5 constraints (5 equalities), 11 linear or quadratic nonzeros
Features:     equality constraints only; wide coefficient range (8e+06)
Reference:    0.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3132.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0))
    x += [m.Var(0) for _ in range(5)]
    m.Equation(-x[1] - x[2] == 1)
    m.Equation(128*x[0] + 128*x[3] == 1)
    m.Equation(-x[2] - x[3] == 1)
    m.Equation(x[4] - x[1] == 0)
    m.Equation(8000000*x[5] - x[4] == 0)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
