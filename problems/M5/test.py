"""test

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  13 variables (0 integer), 7 equations, 5 slacks
Model:        7 variables, 7 constraints (2 equalities), 22 linear or quadratic nonzeros
Features:     two-sided rows
Reference:    -4.75, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       test.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(1, lb=1, ub=2))
    x += [m.Var(0, lb=0) for _ in range(4)]
    m.Equation(x[4] >= 1)
    m.Equation(x[4] <= 3)
    r0 = m.Var(4, lb=4, ub=10)
    m.Equation(r0 == 2*x[2] + x[6])
    m.Equation(x[0] + 2*x[1] - 2*x[2] - 2*x[3] + x[5] >= 1.5)
    m.Equation(-x[2] - x[3] <= 1)
    m.Equation(x[0] + x[5] == 1)
    m.Equation(x[1] - x[2] + x[3] >= 1)
    m.Minimize(x[0] + x[1] - x[3] + x[4] + 3*x[5] - x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
