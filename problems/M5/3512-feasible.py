"""3512-feasible

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  19 variables (0 integer), 10 equations, 0 slacks
Model:        19 variables, 10 constraints (10 equalities), 57 linear or quadratic nonzeros
Features:     equality constraints only
Reference:    0.0, optimal (HiGHS on the source file gives -24, which is rounding: the objective sums terms of
              5e17)
Checked:      model equals the source; same answer
Source:       3512-feasible.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(-999999989, lb=-1000000000, ub=-999999989) for _ in range(5)]
    x += [m.Var(999999999, lb=999999999, ub=1000000000) for _ in range(8)]
    x += [m.Var(-999999990, lb=-1000000000, ub=-999999990) for _ in range(6)]
    m.Equation(x[8] - x[7] + x[13] - x[18] == 0)
    m.Equation(x[17] - x[16] == 0)
    m.Equation(x[1] - x[0] - x[8] + x[9] == 0)
    m.Equation(x[2] - x[1] - x[9] + x[10] - x[17] + x[18] == 0)
    m.Equation(x[11] - x[10] - x[15] + x[16] == 0)
    m.Equation(x[4] - x[3] + x[5] - x[12] == 0)
    m.Equation(x[3] - x[2] - x[13] + x[14] == 0)
    m.Equation(x[6] - x[5] - x[14] + x[15] == 0)
    m.Equation(x[0] - x[4] - x[6] + x[7] == 0)
    m.Equation(x[12] - x[11] == 0)
    m.Minimize(322898756*x[0] - 341262841*x[1] + 485421114*x[2] + 131623047*x[3] - 598680075*x[4] - 545725019*x[5]
        - 52955059*x[6] + 726068482*x[7] - 403169727*x[8] - 341262841*x[9] + 526021831*x[10]
        + 116115101*x[11] - 25092767*x[12] - 259011453*x[13] - 414101970*x[14] + 454702685*x[15]
        - 481061453*x[16] - 44960378*x[17] + 744432569*x[18])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
