"""3499

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  43 variables (43 integer), 11 equations, 0 slacks
Model:        43 variables, 11 constraints (11 equalities), 54 linear or quadratic nonzeros
Features:     pure binary and integer; equality constraints only
Reference:    11460.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       3499.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=262689, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(25)]
    x.append(m.Var(0, lb=0, ub=4587, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=102000, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(x[1] - x[2] + x[3] - x[4] == 0)
    m.Equation(1346*x[5] + 6518*x[6] + 3204*x[7] + 3204*x[8] + 11660*x[9] + 1865*x[10] + 2440*x[11] + 10512*x[12]
        + 3193*x[13] == 27022)
    m.Equation(x[6] + x[14] + x[15] == 1)
    m.Equation(x[6] + x[16] == 1)
    m.Equation(x[17] - x[18] - x[19] + x[20] - x[21] + x[22] - x[23] == 0)
    m.Equation(x[26] - 168*x[24] - 1025*x[25] == 0)
    m.Equation(x[14] - x[16] - x[27] + x[28] - x[29] + x[30] == 0)
    m.Equation(x[31] - 2048*x[24] - 27856*x[25] == 0)
    m.Equation(x[18] + x[32] - x[33] - x[34] + x[35] + x[36] == 0)
    m.Equation(x[31] - 4056*x[23] - 6518*x[27] - 6518*x[28] - 1346*x[37] - 5620*x[38] - 9579*x[39] - 6357*x[40] == 0)
    m.Equation(x[0] - x[26] == 11460)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
