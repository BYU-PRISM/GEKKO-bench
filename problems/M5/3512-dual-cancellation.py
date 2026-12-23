"""3512-dual-cancellation

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         LP, minimize
Solver size:  23 variables (0 integer), 15 equations, 0 slacks
Model:        23 variables, 15 constraints (15 equalities), 82 linear or quadratic nonzeros
Features:     equality constraints only; fixed variables
Reference:    -33.0, optimal (HiGHS on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       3512-dual-cancellation.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(999999998, lb=999999998, ub=1000000000) for _ in range(6)]
    x += [m.Var(-999999997, lb=-1000000000, ub=-999999997) for _ in range(3)]
    x.append(m.Var(999999990, lb=999999990, ub=1000000000))
    x += [m.Var(999999998, lb=999999998, ub=1000000000) for _ in range(5)]
    x += [m.Var(-899999999, lb=-1000000000, ub=-899999999) for _ in range(2)]
    x += [m.Var(499999999, lb=499999999, ub=500000001) for _ in range(6)]
    x += [m.Param(999999999) for _ in range(5)]
    m.Equation(x[26] - x[25] == 0)
    m.Equation(x[6] - x[8] - x[19] + x[20] - x[24] + x[25] == 0)
    m.Equation(x[22] - x[21] - x[23] + x[24] == 0)
    m.Equation(x[12] - x[11] - x[20] + x[21] + x[23] - x[27] == 0)
    m.Equation(x[2] - x[1] + x[15] - x[16] == 0)
    m.Equation(x[1] - x[0] + x[17] - x[22] == 0)
    m.Equation(x[7] - x[6] - x[10] + x[11] == 0)
    m.Equation(x[0] - x[2] - x[3] + x[4] == 0)
    m.Equation(x[14] - x[13] == 0)
    m.Equation(x[5] - x[4] - x[18] + x[19] == 0)
    m.Equation(x[13] - x[12] == 0)
    m.Equation(x[8] - x[7] == 0)
    m.Equation(x[3] - x[5] == 0)
    m.Equation(x[10] - x[14] == 0)
    m.Equation(x[16] - x[15] - x[17] + x[18] - x[26] + x[27] == 0)
    m.Minimize(448490616*x[0] + 403849445*x[1] - 852340062*x[2] - 348413366*x[3] + 219745604*x[4] + 128667762*x[5]
        - 469649735*x[6] + 517246712*x[7] - 47596979*x[8] + 2*x[9] - 51178168*x[10] + 176755522*x[11]
        + 787563265*x[12] - 711518122*x[13] - 201622496*x[14] - 294845557*x[15] + 294845558*x[16]
        + 109003890*x[17] - 337748902*x[18] + 128330511*x[19] - 292894215*x[20] + 710415490*x[21]
        - 317106778*x[22] + 710415492*x[23] - 417521278*x[24] - 148967297*x[25] + 358385685*x[26]
        - 502312603*x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
