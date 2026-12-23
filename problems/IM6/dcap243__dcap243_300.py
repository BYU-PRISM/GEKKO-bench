"""dcap243__dcap243_300

Set:          IM6, SIPLIB, two-stage stochastic programs
Application:  dynamic capacity acquisition and assignment under uncertainty
Type:         MILP, minimize
Solver size:  60 variables (42 integer), 24 equations, 12 slacks
Model:        48 variables, 24 constraints (12 equalities), 132 linear or quadratic nonzeros
Features:     mixed binary
Reference:    3179.20053937, optimal (HiGHS 1.16.0 on the source file)
Checked:      model equals the source; same answer
Source:       dcap243__dcap243_300.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(37)]
    m.Equation(x[0] - x[1] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(x[8] - x[9] <= 0)
    m.Equation(x[2] - x[3] <= 0)
    m.Equation(x[6] - x[7] <= 0)
    m.Equation(x[10] - x[11] <= 0)
    m.Equation(0.830528*x[12] - x[0] + 1.24074*x[15] + 1.385985*x[18] + 0.973029*x[21] <= 0)
    m.Equation(1.102703*x[24] - x[0] - x[4] + 1.337462*x[27] + 1.347084*x[30] + 1.477586*x[33] <= 0)
    m.Equation(1.468332*x[36] - x[0] - x[4] - x[8] + 1.010075*x[39] + 1.281984*x[42] + 1.158147*x[45] <= 0)
    m.Equation(0.830528*x[13] - x[2] + 1.24074*x[16] + 1.385985*x[19] + 0.973029*x[22] <= 0)
    m.Equation(1.102703*x[25] - x[2] - x[6] + 1.337462*x[28] + 1.347084*x[31] + 1.477586*x[34] <= 0)
    m.Equation(1.468332*x[37] - x[2] - x[6] - x[10] + 1.010075*x[40] + 1.281984*x[43] + 1.158147*x[46] <= 0)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[39] + x[40] + x[41] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[42] + x[43] + x[44] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[45] + x[46] + x[47] == 1)
    m.Minimize(5.320331*x[0] + 31.588958*x[1] + 6.044233*x[2] + 19.470536*x[3] + 6.049112*x[4] + 23.493808*x[5]
        + 6.898954*x[6] + 45.286002*x[7] + 6.721661*x[8] + 20.457305*x[9] + 8.77105*x[10]
        + 28.705665*x[11] + 5.073332*x[12] + 9.030889*x[13] + 888.124656*x[14] + 9.806257*x[15]
        + 5.060443*x[16] + 828.621126*x[17] + 7.813535*x[18] + 7.664529*x[19] + 869.123138*x[20]
        + 7.135672*x[21] + 9.464873*x[22] + 570.740952*x[23] + 9.952837*x[24] + 6.32323*x[25]
        + 735.799991*x[26] + 8.401036*x[27] + 8.639461*x[28] + 637.099267*x[29] + 6.427236*x[30]
        + 5.4219*x[31] + 890.988866*x[32] + 9.111307*x[33] + 5.518476*x[34] + 583.279584*x[35]
        + 8.071771*x[36] + 7.643464*x[37] + 546.901539*x[38] + 7.462553*x[39] + 7.65532*x[40]
        + 626.478735*x[41] + 9.88738*x[42] + 9.940199*x[43] + 863.652938*x[44] + 8.743319*x[45]
        + 8.340525*x[46] + 909.144809*x[47])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
