"""issue-3478

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  98 variables (6 integer), 27 equations, 21 slacks
Model:        77 variables, 27 constraints (6 equalities), 231 linear or quadratic nonzeros
Features:     mixed binary; wide coefficient range (1e+09)
Reference:    -6254.734457, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-3478.lp
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=1500))
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=1500))
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=1500))
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=1500))
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(12)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=1500))
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=1500))
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(11)]
    m.Equation(x[71] - 1000000*x[0] == 0)
    m.Equation(1000*x[1] - 0.0008*x[2] - 0.0008*x[3] - 0.0008*x[4] - 0.0008*x[5] - 0.0008*x[6] - 0.0008*x[7]
        - 0.0008*x[8] - 0.0008*x[9] - 0.0008*x[10] - 0.0008*x[11] - 0.0008*x[12] - 0.0008*x[13] + x[71] <= 984401)
    m.Equation(x[72] - 1000000*x[14] == 0)
    m.Equation(1000*x[15] - 0.0008*x[16] - 0.0008*x[17] - 0.0008*x[18] - 0.0008*x[19] - 0.0008*x[20] - 0.0008*x[21]
        - 0.0008*x[22] - 0.0008*x[23] - 0.0008*x[24] - 0.0008*x[25] - 0.0008*x[26] - 0.0008*x[27] + x[72] <= 990503)
    m.Equation(x[73] - 1000000*x[28] == 0)
    m.Equation(1000*x[29] - 0.0008*x[30] - 0.0008*x[31] - 0.0008*x[32] - 0.0008*x[33] - 0.0008*x[34] - 0.0008*x[35]
        - 0.0008*x[36] - 0.0008*x[37] - 0.0008*x[38] - 0.0008*x[39] - 0.0008*x[40] - 0.0008*x[41] + x[73] <= 986979)
    m.Equation(x[74] - 1000000*x[42] == 0)
    m.Equation(1000*x[43] - 0.0008*x[44] - 0.0008*x[45] - 0.0008*x[46] - 0.0008*x[47] - 0.0008*x[48] - 0.0008*x[49]
        - 0.0008*x[50] - 0.0008*x[51] - 0.0008*x[52] - 0.0008*x[53] - 0.0008*x[54] - 0.0008*x[55] + x[74] <= 992642)
    m.Equation(x[75] - 1000000*x[56] == 0)
    m.Equation(1000*x[57] - 0.0008*x[58] - 0.0008*x[59] - 0.0008*x[60] - 0.0008*x[61] - 0.0008*x[62] - 0.0008*x[63]
        + x[75] <= 998344)
    m.Equation(x[76] - 1000000*x[64] == 0)
    m.Equation(1000*x[65] - 0.0008*x[66] - 0.0008*x[67] - 0.0008*x[68] - 0.0008*x[69] - 0.0008*x[70] + x[76] <= 998770)
    m.Equation(x[2] + x[19] + x[37] + x[45] + x[59] <= 1000000)
    m.Equation(x[7] + x[23] + x[34] + x[51] + x[62] + x[70] <= 1000000)
    m.Equation(x[5] + x[21] + x[39] + x[47] + x[68] <= 1000000)
    m.Equation(x[6] + x[17] + x[41] + x[55] <= 1000000)
    m.Equation(x[13] + x[25] + x[38] + x[44] + x[61] <= 1000000)
    m.Equation(x[4] + x[24] + x[36] + x[48] + x[60] + x[67] <= 1000000)
    m.Equation(x[11] + x[16] + x[35] + x[53] + x[63] <= 1000000)
    m.Equation(x[9] + x[22] + x[40] + x[49] + x[69] <= 1000000)
    m.Equation(x[3] + x[26] + x[32] + x[52] <= 1000000)
    m.Equation(x[8] + x[20] + x[33] + x[54] + x[58] <= 1000000)
    m.Equation(x[10] + x[27] + x[30] + x[50] <= 1000000)
    m.Equation(x[12] + x[18] + x[31] + x[46] + x[66] <= 1000000)
    m.Equation(43*x[0] + 16*x[14] + 14*x[28] + 14*x[42] + 38*x[56] + 46*x[64] <= 85)
    m.Equation(47*x[0] + 25*x[14] + 22*x[28] + 19*x[42] + 39*x[56] + 50*x[64] <= 101)
    m.Equation(51*x[0] + 54*x[14] + 52*x[28] + 60*x[42] + 28*x[56] + 44*x[64] <= 144)
    m.Minimize(0.0001*x[2] - 2421*x[0] - 1.2105*x[1] + 0.0002*x[3] + 0.0002*x[4] + 0.0003*x[5] + 0.0003*x[6]
        + 0.0001*x[7] + 0.0001*x[8] + 0.0003*x[9] + 0.0002*x[10] + 0.0003*x[11] + 0.0002*x[12]
        + 0.0001*x[13] - 2662*x[14] - 1.331*x[15] + 0.0003*x[16] + 0.0003*x[17] + 0.0002*x[18]
        + 0.0001*x[19] + 0.0001*x[20] + 0.0003*x[21] + 0.0003*x[22] + 0.0001*x[23] + 0.0002*x[24]
        + 0.0001*x[25] + 0.0002*x[26] + 0.0002*x[27] - 3017*x[28] - 1.5085*x[29] + 0.0002*x[30]
        + 0.0002*x[31] + 0.0002*x[32] + 0.0001*x[33] + 0.0001*x[34] + 0.0003*x[35] + 0.0002*x[36]
        + 0.0001*x[37] + 0.0001*x[38] + 0.0003*x[39] + 0.0003*x[40] + 0.0003*x[41] - 3569*x[42]
        - 1.7845*x[43] + 0.0001*x[44] + 0.0001*x[45] + 0.0002*x[46] + 0.0003*x[47] + 0.0002*x[48]
        + 0.0003*x[49] + 0.0002*x[50] + 0.0001*x[51] + 0.0002*x[52] + 0.0003*x[53] + 0.0001*x[54]
        + 0.0003*x[55] - 221*x[56] - 0.1105*x[57] + 0.0001*x[58] + 0.0001*x[59] + 0.0002*x[60]
        + 0.0001*x[61] + 0.0001*x[62] + 0.0003*x[63] - 272*x[64] - 0.136*x[65] + 0.0002*x[66]
        + 0.0002*x[67] + 0.0003*x[68] + 0.0003*x[69] + 0.0001*x[70])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
