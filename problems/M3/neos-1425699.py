"""neos-1425699

Set:          M3, MIPLIB 2017 collection, easy part
Application:  application not documented by the source
Type:         MILP, minimize
Solver size:  168 variables (85 integer), 89 equations, 63 slacks
Model:        105 variables, 89 constraints (26 equalities), 508 linear or quadratic nonzeros
Features:     mixed binary and integer
Reference:    3179698977.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; same answer
Source:       neos-1425699.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(20)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=90028, integer=integer) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=105770, integer=integer) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=195798, integer=integer) for _ in range(70)]
    m.Equation(x[25] + x[26] + x[27] + x[28] + x[29] <= 90028)
    m.Equation(x[30] + x[31] + x[32] + x[33] + x[34] <= 105770)
    m.Equation(x[25] - 195798*x[20] + x[30] <= 0)
    m.Equation(x[26] - 195798*x[21] + x[31] <= 0)
    m.Equation(x[27] - 195798*x[22] + x[32] <= 0)
    m.Equation(x[28] - 195798*x[23] + x[33] <= 0)
    m.Equation(x[29] - 195798*x[24] + x[34] <= 0)
    m.Equation(x[35] + x[49] + x[63] + x[77] + x[91] >= 5060.92)
    m.Equation(x[35] + x[49] + x[63] + x[77] + x[91] >= 1394.72)
    m.Equation(x[35] + x[49] + x[63] + x[77] + x[91] >= 6348.92)
    m.Equation(x[35] + x[49] + x[63] + x[77] + x[91] >= 629.28)
    m.Equation(x[36] + x[50] + x[64] + x[78] + x[92] >= 3102.24)
    m.Equation(x[36] + x[50] + x[64] + x[78] + x[92] >= 4012.12)
    m.Equation(x[36] + x[50] + x[64] + x[78] + x[92] >= 3874.12)
    m.Equation(x[36] + x[50] + x[64] + x[78] + x[92] >= 2482.16)
    m.Equation(x[37] + x[51] + x[65] + x[79] + x[93] >= 5662.6)
    m.Equation(x[37] + x[51] + x[65] + x[79] + x[93] >= 1827.12)
    m.Equation(x[37] + x[51] + x[65] + x[79] + x[93] >= 5434.44)
    m.Equation(x[37] + x[51] + x[65] + x[79] + x[93] >= 2624.76)
    m.Equation(x[38] + x[52] + x[66] + x[80] + x[94] >= 1394.72)
    m.Equation(x[38] + x[52] + x[66] + x[80] + x[94] >= 4090.32)
    m.Equation(x[38] + x[52] + x[66] + x[80] + x[94] >= 3656.08)
    m.Equation(x[38] + x[52] + x[66] + x[80] + x[94] >= 6035.2)
    m.Equation(x[39] + x[53] + x[67] + x[81] + x[95] >= 3102.24)
    m.Equation(x[39] + x[53] + x[67] + x[81] + x[95] >= 559.36)
    m.Equation(x[39] + x[53] + x[67] + x[81] + x[95] >= 4986.4)
    m.Equation(x[39] + x[53] + x[67] + x[81] + x[95] >= 4637.72)
    m.Equation(x[40] + x[54] + x[68] + x[82] + x[96] >= 5837.4)
    m.Equation(x[40] + x[54] + x[68] + x[82] + x[96] >= 3451.84)
    m.Equation(x[40] + x[54] + x[68] + x[82] + x[96] >= 2156.48)
    m.Equation(x[40] + x[54] + x[68] + x[82] + x[96] >= 2555.76)
    m.Equation(x[41] + x[55] + x[69] + x[83] + x[97] >= 6538.44)
    m.Equation(x[41] + x[55] + x[69] + x[83] + x[97] >= 1391.04)
    m.Equation(x[41] + x[55] + x[69] + x[83] + x[97] >= 1487.64)
    m.Equation(x[41] + x[55] + x[69] + x[83] + x[97] >= 1808.72)
    m.Equation(x[42] + x[56] + x[70] + x[84] + x[98] >= 950.36)
    m.Equation(x[42] + x[56] + x[70] + x[84] + x[98] >= 6259.68)
    m.Equation(x[42] + x[56] + x[70] + x[84] + x[98] >= 3992.8)
    m.Equation(x[42] + x[56] + x[70] + x[84] + x[98] >= 5611.08)
    m.Equation(x[43] + x[57] + x[71] + x[85] + x[99] >= 1763.64)
    m.Equation(x[43] + x[57] + x[71] + x[85] + x[99] >= 3524.52)
    m.Equation(x[43] + x[57] + x[71] + x[85] + x[99] >= 2320.24)
    m.Equation(x[43] + x[57] + x[71] + x[85] + x[99] >= 6605.6)
    m.Equation(x[44] + x[58] + x[72] + x[86] + x[100] >= 2128.88)
    m.Equation(x[44] + x[58] + x[72] + x[86] + x[100] >= 6772.12)
    m.Equation(x[44] + x[58] + x[72] + x[86] + x[100] >= 5324.04)
    m.Equation(x[44] + x[58] + x[72] + x[86] + x[100] >= 6386.64)
    m.Equation(x[45] + x[59] + x[73] + x[87] + x[101] >= 6059.12)
    m.Equation(x[45] + x[59] + x[73] + x[87] + x[101] >= 2140.84)
    m.Equation(x[45] + x[59] + x[73] + x[87] + x[101] >= 5864.08)
    m.Equation(x[45] + x[59] + x[73] + x[87] + x[101] >= 6368.24)
    m.Equation(x[46] + x[60] + x[74] + x[88] + x[102] >= 796.72)
    m.Equation(x[46] + x[60] + x[74] + x[88] + x[102] >= 977.04)
    m.Equation(x[46] + x[60] + x[74] + x[88] + x[102] >= 1076.4)
    m.Equation(x[46] + x[60] + x[74] + x[88] + x[102] >= 1037.76)
    m.Equation(x[47] + x[61] + x[75] + x[89] + x[103] >= 814.2)
    m.Equation(x[47] + x[61] + x[75] + x[89] + x[103] >= 1130.68)
    m.Equation(x[47] + x[61] + x[75] + x[89] + x[103] >= 921.84)
    m.Equation(x[47] + x[61] + x[75] + x[89] + x[103] >= 1003.72)
    m.Equation(x[48] + x[62] + x[76] + x[90] + x[104] >= 1382.76)
    m.Equation(x[48] + x[62] + x[76] + x[90] + x[104] >= 700.12)
    m.Equation(x[48] + x[62] + x[76] + x[90] + x[104] >= 690)
    m.Equation(x[48] + x[62] + x[76] + x[90] + x[104] >= 1388.28)
    m.Equation(x[25] + x[30] - x[35] - x[36] - x[37] - x[38] - x[39] - x[40] - x[41] - x[42] - x[43] - x[44] - x[45]
        - x[46] - x[47] - x[48] == 0)
    m.Equation(x[26] + x[31] - x[49] - x[50] - x[51] - x[52] - x[53] - x[54] - x[55] - x[56] - x[57] - x[58] - x[59]
        - x[60] - x[61] - x[62] == 0)
    m.Equation(x[27] + x[32] - x[63] - x[64] - x[65] - x[66] - x[67] - x[68] - x[69] - x[70] - x[71] - x[72] - x[73]
        - x[74] - x[75] - x[76] == 0)
    m.Equation(x[28] + x[33] - x[77] - x[78] - x[79] - x[80] - x[81] - x[82] - x[83] - x[84] - x[85] - x[86] - x[87]
        - x[88] - x[89] - x[90] == 0)
    m.Equation(x[29] + x[34] - x[91] - x[92] - x[93] - x[94] - x[95] - x[96] - x[97] - x[98] - x[99] - x[100] - x[101]
        - x[102] - x[103] - x[104] == 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] == 4)
    m.Equation(2*x[25] - 4*x[0] == 0)
    m.Equation(2*x[26] - 4*x[4] == 0)
    m.Equation(2*x[27] - 4*x[8] == 0)
    m.Equation(2*x[28] - 4*x[12] == 0)
    m.Equation(2*x[29] - 4*x[16] == 0)
    m.Equation(2*x[25] - 4*x[1] == 0)
    m.Equation(2*x[26] - 4*x[5] == 0)
    m.Equation(2*x[27] - 4*x[9] == 0)
    m.Equation(2*x[28] - 4*x[13] == 0)
    m.Equation(2*x[29] - 4*x[17] == 0)
    m.Equation(2*x[30] - 4*x[2] == 0)
    m.Equation(2*x[31] - 4*x[6] == 0)
    m.Equation(2*x[32] - 4*x[10] == 0)
    m.Equation(2*x[33] - 4*x[14] == 0)
    m.Equation(2*x[34] - 4*x[18] == 0)
    m.Equation(2*x[30] - 4*x[3] == 0)
    m.Equation(2*x[31] - 4*x[7] == 0)
    m.Equation(2*x[32] - 4*x[11] == 0)
    m.Equation(2*x[33] - 4*x[15] == 0)
    m.Equation(2*x[34] - 4*x[19] == 0)
    m.Minimize(75000000*x[20] + 68000000*x[21] + 70000000*x[22] + 54000000*x[23] + 55000000*x[24] + 60448*x[26]
        + 63532*x[27] + 73406*x[28] + 56196*x[29] + 62348*x[30] + 56544*x[32] + 63212*x[33] + 48278*x[34]
        + 60448*x[36] + 63532*x[37] + 63406*x[38] + 55431*x[39] + 55156*x[40] + 39841*x[41] + 55430*x[42]
        + 48725*x[43] + 39290*x[44] + 51965*x[45] + 74440*x[46] + 71367*x[47] + 53172*x[48] + 62348*x[49]
        + 56544*x[51] + 63212*x[52] + 72296*x[53] + 48278*x[54] + 62732*x[55] + 48057*x[56] + 69456*x[57]
        + 79416*x[58] + 48038*x[59] + 53658*x[60] + 95095*x[61] + 107890*x[62] + 71347*x[63] + 67297*x[64]
        + 111165*x[66] + 98520*x[67] + 39841*x[68] + 54919*x[69] + 43197*x[70] + 68329*x[71] + 89563*x[72]
        + 34803*x[73] + 109270*x[74] + 120780*x[75] + 104410*x[76] + 116169*x[77] + 94912*x[78]
        + 129052*x[79] + 84486*x[81] + 118928*x[82] + 121019*x[83] + 114463*x[84] + 131037*x[85]
        + 132660*x[86] + 109161*x[87] + 21355*x[88] + 97449*x[89] + 147492*x[90] + 66933*x[91]
        + 52956*x[92] + 36879*x[93] + 97017*x[94] + 80288*x[95] + 51247*x[97] + 34165*x[98] + 70038*x[99]
        + 81413*x[100] + 30748*x[101] + 84600*x[102] + 102670*x[103] + 95271*x[104])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
