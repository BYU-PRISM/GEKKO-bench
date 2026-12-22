"""wastewater11m1

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  126 variables (0 integer), 42 equations, 8 slacks
Model:        118 variables, 42 constraints (34 equalities), 276 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    2127.115385, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastewater11m1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(118)]
    m.Equation(12*x[82] + 50*x[89] + 500*x[96] + 400*x[103] + 120*x[110] + x[14]*x[7] + x[21]*x[8] + x[28]*x[9]
        + x[35]*x[10] + x[42]*x[11] + x[49]*x[12] + x[56]*x[13] - x[70]*x[0] == 0)
    m.Equation(12*x[83] + 50*x[90] + 500*x[97] + 400*x[104] + 120*x[111] + x[15]*x[7] + x[22]*x[8] + x[29]*x[9]
        + x[36]*x[10] + x[43]*x[11] + x[50]*x[12] + x[57]*x[13] - x[71]*x[1] == 0)
    m.Equation(12*x[84] + 50*x[91] + 500*x[98] + 400*x[105] + 120*x[112] + x[16]*x[7] + x[23]*x[8] + x[30]*x[9]
        + x[37]*x[10] + x[44]*x[11] + x[51]*x[12] + x[58]*x[13] - x[72]*x[2] == 0)
    m.Equation(12*x[85] + 50*x[92] + 500*x[99] + 400*x[106] + 120*x[113] + x[17]*x[7] + x[24]*x[8] + x[31]*x[9]
        + x[38]*x[10] + x[45]*x[11] + x[52]*x[12] + x[59]*x[13] - x[73]*x[3] == 0)
    m.Equation(12*x[86] + 50*x[93] + 500*x[100] + 400*x[107] + 120*x[114] + x[18]*x[7] + x[25]*x[8] + x[32]*x[9]
        + x[39]*x[10] + x[46]*x[11] + x[53]*x[12] + x[60]*x[13] - x[74]*x[4] == 0)
    m.Equation(12*x[87] + 50*x[94] + 500*x[101] + 400*x[108] + 120*x[115] + x[19]*x[7] + x[26]*x[8] + x[33]*x[9]
        + x[40]*x[10] + x[47]*x[11] + x[54]*x[12] + x[61]*x[13] - x[75]*x[5] == 0)
    m.Equation(12*x[88] + 50*x[95] + 500*x[102] + 400*x[109] + 120*x[116] + x[20]*x[7] + x[27]*x[8] + x[34]*x[9]
        + x[41]*x[10] + x[48]*x[11] + x[55]*x[12] + x[62]*x[13] - x[76]*x[6] == 0)
    m.Equation(12*x[77] + 50*x[78] + 500*x[79] + 400*x[80] + 120*x[81] - 4*x[117] + x[63]*x[7] + x[64]*x[8]
        + x[65]*x[9] + x[66]*x[10] + x[67]*x[11] + x[68]*x[12] + x[69]*x[13] <= 0)
    m.Equation(-x[77] - x[82] - x[83] - x[84] - x[85] - x[86] - x[87] - x[88] == -80)
    m.Equation(-x[78] - x[89] - x[90] - x[91] - x[92] - x[93] - x[94] - x[95] == -450)
    m.Equation(-x[79] - x[96] - x[97] - x[98] - x[99] - x[100] - x[101] - x[102] == -230)
    m.Equation(-x[80] - x[103] - x[104] - x[105] - x[106] - x[107] - x[108] - x[109] == -90)
    m.Equation(-x[81] - x[110] - x[111] - x[112] - x[113] - x[114] - x[115] - x[116] == -330)
    m.Equation(x[70] - x[14] - x[21] - x[28] - x[35] - x[42] - x[49] - x[56] - x[82] - x[89] - x[96] - x[103] - x[110] == 0)
    m.Equation(x[71] - x[15] - x[22] - x[29] - x[36] - x[43] - x[50] - x[57] - x[83] - x[90] - x[97] - x[104] - x[111] == 0)
    m.Equation(x[72] - x[16] - x[23] - x[30] - x[37] - x[44] - x[51] - x[58] - x[84] - x[91] - x[98] - x[105] - x[112] == 0)
    m.Equation(x[73] - x[17] - x[24] - x[31] - x[38] - x[45] - x[52] - x[59] - x[85] - x[92] - x[99] - x[106] - x[113] == 0)
    m.Equation(x[74] - x[18] - x[25] - x[32] - x[39] - x[46] - x[53] - x[60] - x[86] - x[93] - x[100] - x[107]
        - x[114] == 0)
    m.Equation(x[75] - x[19] - x[26] - x[33] - x[40] - x[47] - x[54] - x[61] - x[87] - x[94] - x[101] - x[108]
        - x[115] == 0)
    m.Equation(x[76] - x[20] - x[27] - x[34] - x[41] - x[48] - x[55] - x[62] - x[88] - x[95] - x[102] - x[109]
        - x[116] == 0)
    m.Equation(x[70] - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[63] == 0)
    m.Equation(x[71] - x[21] - x[22] - x[23] - x[24] - x[25] - x[26] - x[27] - x[64] == 0)
    m.Equation(x[72] - x[28] - x[29] - x[30] - x[31] - x[32] - x[33] - x[34] - x[65] == 0)
    m.Equation(x[73] - x[35] - x[36] - x[37] - x[38] - x[39] - x[40] - x[41] - x[66] == 0)
    m.Equation(x[74] - x[42] - x[43] - x[44] - x[45] - x[46] - x[47] - x[48] - x[67] == 0)
    m.Equation(x[75] - x[49] - x[50] - x[51] - x[52] - x[53] - x[54] - x[55] - x[68] == 0)
    m.Equation(x[76] - x[56] - x[57] - x[58] - x[59] - x[60] - x[61] - x[62] - x[69] == 0)
    m.Equation(x[117] - x[63] - x[64] - x[65] - x[66] - x[67] - x[68] - x[69] - x[77] - x[78] - x[79] - x[80] - x[81] == 0)
    m.Equation(x[0] <= 400)
    m.Equation(x[1] <= 100)
    m.Equation(x[2] <= 50)
    m.Equation(x[3] <= 570)
    m.Equation(x[4] <= 100)
    m.Equation(x[5] <= 30)
    m.Equation(x[6] <= 640)
    m.Equation(x[7] - 0.9*x[0] == 0)
    m.Equation(x[8] - 0.6*x[1] == 0)
    m.Equation(x[9] - 0.15*x[2] == 0)
    m.Equation(x[10] - 0.26*x[3] == 0)
    m.Equation(x[11] - 0.1*x[4] == 0)
    m.Equation(x[12] - 0.4*x[5] == 0)
    m.Equation(x[13] - 0.3*x[6] == 0)
    m.Minimize(x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
