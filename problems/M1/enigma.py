"""enigma

Set:          M1, MIPLIB 3
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  100 variables (100 integer), 21 equations, 0 slacks
Model:        100 variables, 21 constraints (21 equalities), 298 linear or quadratic nonzeros
Features:     pure binary; equality constraints only
Reference:    0.0, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; same answer
Source:       enigma.gz
Also in:      M5/enigma
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(100)]
    m.Equation(x[0] + x[10] + x[20] + x[30] + x[40] + x[50] + x[60] + x[70] + x[80] + x[90] == 1)
    m.Equation(x[1] + x[11] + x[21] + x[31] + x[41] + x[51] + x[61] + x[71] + x[81] + x[91] == 1)
    m.Equation(x[2] + x[12] + x[22] + x[32] + x[42] + x[52] + x[62] + x[72] + x[82] + x[92] == 1)
    m.Equation(x[3] + x[13] + x[23] + x[33] + x[43] + x[53] + x[63] + x[73] + x[83] + x[93] == 1)
    m.Equation(x[4] + x[14] + x[24] + x[34] + x[44] + x[54] + x[64] + x[74] + x[84] + x[94] == 1)
    m.Equation(x[5] + x[15] + x[25] + x[35] + x[45] + x[55] + x[65] + x[75] + x[85] + x[95] == 1)
    m.Equation(x[6] + x[16] + x[26] + x[36] + x[46] + x[56] + x[66] + x[76] + x[86] + x[96] == 1)
    m.Equation(x[7] + x[17] + x[27] + x[37] + x[47] + x[57] + x[67] + x[77] + x[87] + x[97] == 1)
    m.Equation(x[8] + x[18] + x[28] + x[38] + x[48] + x[58] + x[68] + x[78] + x[88] + x[98] == 1)
    m.Equation(x[9] + x[19] + x[29] + x[39] + x[49] + x[59] + x[69] + x[79] + x[89] + x[99] == 1)
    t0 = m.Intermediate(202*x[1] + 404*x[2] + 606*x[3] + 808*x[4] + 1010*x[5] + 1212*x[6] + 1414*x[7] + 1616*x[8] + 1818*x[9]
        - 79*x[11] - 158*x[12] - 237*x[13] - 316*x[14] - 395*x[15] - 474*x[16] - 553*x[17] - 632*x[18]
        - 711*x[19] + 100023*x[21] + 200046*x[22] + 300069*x[23] + 400092*x[24] + 500115*x[25]
        + 600138*x[26] + 700161*x[27] + 800184*x[28] + 900207*x[29] - 89810*x[31] - 179620*x[32]
        - 269430*x[33] - 359240*x[34] - 449050*x[35] - 538860*x[36] - 628670*x[37] - 718480*x[38]
        - 808290*x[39] - 9980*x[41] - 19960*x[42] - 29940*x[43] - 39920*x[44] - 49900*x[45] - 59880*x[46]
        - 69860*x[47] - 79840*x[48] - 89820*x[49] + 1000*x[51] + 2000*x[52] + 3000*x[53] + 4000*x[54]
        + 5000*x[55] + 6000*x[56] + 7000*x[57] + 8000*x[58] + 9000*x[59] + 100*x[61] + 200*x[62]
        + 300*x[63] + 400*x[64] + 500*x[65] + 600*x[66] + 700*x[67] + 800*x[68] + 900*x[69] + 10000*x[71]
        + 20000*x[72] + 30000*x[73] + 40000*x[74] + 50000*x[75] + 60000*x[76] + 70000*x[77] + 80000*x[78]
        + 90000*x[79] + 100*x[81] + 200*x[82] + 300*x[83] + 400*x[84] + 500*x[85] + 600*x[86] + 700*x[87]
        + 800*x[88])
    t1 = m.Intermediate(900*x[89] - x[91] - 2*x[92] - 3*x[93] - 4*x[94] - 5*x[95] - 6*x[96] - 7*x[97] - 8*x[98] - 9*x[99])
    m.Equation(t0 + t1 == 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] == 1)
    m.Equation(x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] == 1)
    m.Equation(x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] == 1)
    m.Equation(x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] == 1)
    m.Equation(x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] == 1)
    m.Equation(x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77] + x[78] + x[79] == 1)
    m.Equation(x[80] + x[81] + x[82] + x[83] + x[84] + x[85] + x[86] + x[87] + x[88] + x[89] == 1)
    m.Equation(x[90] + x[91] + x[92] + x[93] + x[94] + x[95] + x[96] + x[97] + x[98] + x[99] == 1)
    m.Minimize(x[1] + 2*x[2] + 3*x[3] + 4*x[4] + 5*x[5] + 6*x[6] + 7*x[7] + 8*x[8] + 9*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
