"""graphpart_2pm-0077-0777

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  147 variables (147 integer), 49 equations, 0 slacks
Model:        147 variables, 49 constraints (49 equalities), 147 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -40.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_2pm-0077-0777.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(147)]
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Equation(x[3] + x[4] + x[5] == 1)
    m.Equation(x[6] + x[7] + x[8] == 1)
    m.Equation(x[9] + x[10] + x[11] == 1)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Equation(x[39] + x[40] + x[41] == 1)
    m.Equation(x[42] + x[43] + x[44] == 1)
    m.Equation(x[45] + x[46] + x[47] == 1)
    m.Equation(x[48] + x[49] + x[50] == 1)
    m.Equation(x[51] + x[52] + x[53] == 1)
    m.Equation(x[54] + x[55] + x[56] == 1)
    m.Equation(x[57] + x[58] + x[59] == 1)
    m.Equation(x[60] + x[61] + x[62] == 1)
    m.Equation(x[63] + x[64] + x[65] == 1)
    m.Equation(x[66] + x[67] + x[68] == 1)
    m.Equation(x[69] + x[70] + x[71] == 1)
    m.Equation(x[72] + x[73] + x[74] == 1)
    m.Equation(x[75] + x[76] + x[77] == 1)
    m.Equation(x[78] + x[79] + x[80] == 1)
    m.Equation(x[81] + x[82] + x[83] == 1)
    m.Equation(x[84] + x[85] + x[86] == 1)
    m.Equation(x[87] + x[88] + x[89] == 1)
    m.Equation(x[90] + x[91] + x[92] == 1)
    m.Equation(x[93] + x[94] + x[95] == 1)
    m.Equation(x[96] + x[97] + x[98] == 1)
    m.Equation(x[99] + x[100] + x[101] == 1)
    m.Equation(x[102] + x[103] + x[104] == 1)
    m.Equation(x[105] + x[106] + x[107] == 1)
    m.Equation(x[108] + x[109] + x[110] == 1)
    m.Equation(x[111] + x[112] + x[113] == 1)
    m.Equation(x[114] + x[115] + x[116] == 1)
    m.Equation(x[117] + x[118] + x[119] == 1)
    m.Equation(x[120] + x[121] + x[122] == 1)
    m.Equation(x[123] + x[124] + x[125] == 1)
    m.Equation(x[126] + x[127] + x[128] == 1)
    m.Equation(x[129] + x[130] + x[131] == 1)
    m.Equation(x[132] + x[133] + x[134] == 1)
    m.Equation(x[135] + x[136] + x[137] == 1)
    m.Equation(x[138] + x[139] + x[140] == 1)
    m.Equation(x[141] + x[142] + x[143] == 1)
    m.Equation(x[144] + x[145] + x[146] == 1)
    t0 = m.Intermediate(x[0]*x[3] - x[0]*x[18] + x[0]*x[21] - x[0]*x[126] + x[1]*x[4] - x[1]*x[19] + x[1]*x[22] - x[1]*x[127]
        + x[2]*x[5] - x[2]*x[20] + x[2]*x[23] - x[2]*x[128] - x[3]*x[6] + x[3]*x[24] + x[3]*x[129]
        - x[4]*x[7] + x[4]*x[25] + x[4]*x[130] - x[5]*x[8] + x[5]*x[26] + x[5]*x[131] - x[6]*x[9]
        - x[6]*x[27] - x[6]*x[132] - x[7]*x[10] - x[7]*x[28] - x[7]*x[133] - x[8]*x[11] - x[8]*x[29]
        - x[8]*x[134] - x[9]*x[12] + x[9]*x[30] + x[9]*x[135] - x[10]*x[13] + x[10]*x[31] + x[10]*x[136]
        - x[11]*x[14] + x[11]*x[32] + x[11]*x[137] + x[12]*x[15] - x[12]*x[33] + x[12]*x[138]
        + x[13]*x[16] - x[13]*x[34] + x[13]*x[139] + x[14]*x[17] - x[14]*x[35] + x[14]*x[140]
        + x[15]*x[18] + x[15]*x[36] - x[15]*x[141] + x[16]*x[19] + x[16]*x[37] - x[16]*x[142]
        + x[17]*x[20] + x[17]*x[38] - x[17]*x[143] + x[18]*x[39] + x[18]*x[144] + x[19]*x[40]
        + x[19]*x[145] + x[20]*x[41] + x[20]*x[146] + x[21]*x[24] + x[21]*x[39] - x[21]*x[42]
        + x[22]*x[25] + x[22]*x[40] - x[22]*x[43] + x[23]*x[26] + x[23]*x[41] - x[23]*x[44] - x[24]*x[27]
        - x[24]*x[45] - x[25]*x[28] - x[25]*x[46] - x[26]*x[29] - x[26]*x[47] + x[27]*x[30] + x[27]*x[48])
    t1 = m.Intermediate(x[28]*x[31] + x[28]*x[49] + x[29]*x[32] + x[29]*x[50] + x[30]*x[33] + x[30]*x[51] + x[31]*x[34]
        + x[31]*x[52] + x[32]*x[35] + x[32]*x[53] + x[33]*x[36] - x[33]*x[54] + x[34]*x[37] - x[34]*x[55]
        + x[35]*x[38] - x[35]*x[56] - x[36]*x[39] + x[36]*x[57] - x[37]*x[40] + x[37]*x[58] - x[38]*x[41]
        + x[38]*x[59] - x[39]*x[60] - x[40]*x[61] - x[41]*x[62] - x[42]*x[45] - x[42]*x[60] - x[42]*x[63]
        - x[43]*x[46] - x[43]*x[61] - x[43]*x[64] - x[44]*x[47] - x[44]*x[62] - x[44]*x[65] - x[45]*x[48]
        + x[45]*x[66] - x[46]*x[49] + x[46]*x[67] - x[47]*x[50] + x[47]*x[68] - x[48]*x[51] + x[48]*x[69]
        - x[49]*x[52] + x[49]*x[70] - x[50]*x[53] + x[50]*x[71] - x[51]*x[54] + x[51]*x[72] - x[52]*x[55]
        + x[52]*x[73] - x[53]*x[56] + x[53]*x[74] - x[54]*x[57] - x[54]*x[75] - x[55]*x[58] - x[55]*x[76]
        - x[56]*x[59] - x[56]*x[77] + x[57]*x[60] - x[57]*x[78] + x[58]*x[61] - x[58]*x[79] + x[59]*x[62]
        - x[59]*x[80] + x[60]*x[81] + x[61]*x[82] + x[62]*x[83] - x[63]*x[66] + x[63]*x[81] + x[63]*x[84]
        - x[64]*x[67] + x[64]*x[82] + x[64]*x[85] - x[65]*x[68] + x[65]*x[83] + x[65]*x[86] - x[66]*x[69]
        - x[66]*x[87] - x[67]*x[70] - x[67]*x[88])
    t2 = m.Intermediate(x[69]*x[72] - x[68]*x[71] - x[68]*x[89] + x[69]*x[90] + x[70]*x[73] + x[70]*x[91] + x[71]*x[74]
        + x[71]*x[92] + x[72]*x[75] - x[72]*x[93] + x[73]*x[76] - x[73]*x[94] + x[74]*x[77] - x[74]*x[95]
        - x[75]*x[78] + x[75]*x[96] - x[76]*x[79] + x[76]*x[97] - x[77]*x[80] + x[77]*x[98] + x[78]*x[81]
        + x[78]*x[99] + x[79]*x[82] + x[79]*x[100] + x[80]*x[83] + x[80]*x[101] - x[81]*x[102]
        - x[82]*x[103] - x[83]*x[104] + x[84]*x[87] - x[84]*x[102] + x[84]*x[105] + x[85]*x[88]
        - x[85]*x[103] + x[85]*x[106] + x[86]*x[89] - x[86]*x[104] + x[86]*x[107] - x[87]*x[90]
        - x[87]*x[108] - x[88]*x[91] - x[88]*x[109] - x[89]*x[92] - x[89]*x[110] + x[90]*x[93]
        + x[90]*x[111] + x[91]*x[94] + x[91]*x[112] + x[92]*x[95] + x[92]*x[113] - x[93]*x[96]
        - x[93]*x[114] - x[94]*x[97] - x[94]*x[115] - x[95]*x[98] - x[95]*x[116] - x[96]*x[99]
        - x[96]*x[117] - x[97]*x[100] - x[97]*x[118] - x[98]*x[101] - x[98]*x[119] - x[99]*x[102]
        - x[99]*x[120] - x[100]*x[103] - x[100]*x[121] - x[101]*x[104] - x[101]*x[122] - x[102]*x[123]
        - x[103]*x[124] - x[104]*x[125] - x[105]*x[108] - x[105]*x[123] + x[105]*x[126] - x[106]*x[109]
        - x[106]*x[124] + x[106]*x[127] - x[107]*x[110] - x[107]*x[125] + x[107]*x[128])
    t3 = m.Intermediate(x[111]*x[114] - x[108]*x[111] - x[108]*x[129] - x[109]*x[112] - x[109]*x[130] - x[110]*x[113]
        - x[110]*x[131] + x[111]*x[132] + x[112]*x[115] + x[112]*x[133] + x[113]*x[116] + x[113]*x[134]
        + x[114]*x[117] - x[114]*x[135] + x[115]*x[118] - x[115]*x[136] + x[116]*x[119] - x[116]*x[137]
        - x[117]*x[120] + x[117]*x[138] - x[118]*x[121] + x[118]*x[139] - x[119]*x[122] + x[119]*x[140]
        + x[120]*x[123] + x[120]*x[141] + x[121]*x[124] + x[121]*x[142] + x[122]*x[125] + x[122]*x[143]
        - x[123]*x[144] - x[124]*x[145] - x[125]*x[146] - x[126]*x[129] + x[126]*x[144] - x[127]*x[130]
        + x[127]*x[145] - x[128]*x[131] + x[128]*x[146] + x[129]*x[132] + x[130]*x[133] + x[131]*x[134]
        - x[132]*x[135] - x[133]*x[136] - x[134]*x[137] + x[135]*x[138] + x[136]*x[139] + x[137]*x[140]
        + x[138]*x[141] + x[139]*x[142] + x[140]*x[143] + x[141]*x[144] + x[142]*x[145] + x[143]*x[146])
    m.Minimize(t0 + t1 + t2 + t3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
