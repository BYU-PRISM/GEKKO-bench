"""graphpart_2pm-0066-0066

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  108 variables (108 integer), 36 equations, 0 slacks
Model:        108 variables, 36 constraints (36 equalities), 108 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -29.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_2pm-0066-0066.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(108)]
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
    t0 = m.Intermediate(x[0]*x[3] + x[0]*x[15] + x[0]*x[18] + x[0]*x[90] + x[1]*x[4] + x[1]*x[16] + x[1]*x[19] + x[1]*x[91]
        + x[2]*x[5] + x[2]*x[17] + x[2]*x[20] + x[2]*x[92] + x[3]*x[6] + x[3]*x[21] + x[3]*x[93]
        + x[4]*x[7] + x[4]*x[22] + x[4]*x[94] + x[5]*x[8] + x[5]*x[23] + x[5]*x[95] + x[6]*x[9]
        - x[6]*x[24] + x[6]*x[96] + x[7]*x[10] - x[7]*x[25] + x[7]*x[97] + x[8]*x[11] - x[8]*x[26]
        + x[8]*x[98] - x[9]*x[12] + x[9]*x[27] - x[9]*x[99] - x[10]*x[13] + x[10]*x[28] - x[10]*x[100]
        - x[11]*x[14] + x[11]*x[29] - x[11]*x[101] + x[12]*x[15] - x[12]*x[30] + x[12]*x[102]
        + x[13]*x[16] - x[13]*x[31] + x[13]*x[103] + x[14]*x[17] - x[14]*x[32] + x[14]*x[104]
        + x[15]*x[33] - x[15]*x[105] + x[16]*x[34] - x[16]*x[106] + x[17]*x[35] - x[17]*x[107]
        - x[18]*x[21] + x[18]*x[33] + x[18]*x[36] - x[19]*x[22] + x[19]*x[34] + x[19]*x[37] - x[20]*x[23]
        + x[20]*x[35] + x[20]*x[38] - x[21]*x[24] - x[21]*x[39] - x[22]*x[25] - x[22]*x[40] - x[23]*x[26]
        - x[23]*x[41] - x[24]*x[27] + x[24]*x[42] - x[25]*x[28] + x[25]*x[43] - x[26]*x[29] + x[26]*x[44]
        - x[27]*x[30] - x[27]*x[45] - x[28]*x[31] - x[28]*x[46] - x[29]*x[32])
    t1 = m.Intermediate(x[30]*x[48] - x[29]*x[47] - x[30]*x[33] - x[31]*x[34] + x[31]*x[49] - x[32]*x[35] + x[32]*x[50]
        - x[33]*x[51] - x[34]*x[52] - x[35]*x[53] + x[36]*x[39] - x[36]*x[51] - x[36]*x[54] + x[37]*x[40]
        - x[37]*x[52] - x[37]*x[55] + x[38]*x[41] - x[38]*x[53] - x[38]*x[56] + x[39]*x[42] + x[39]*x[57]
        + x[40]*x[43] + x[40]*x[58] + x[41]*x[44] + x[41]*x[59] - x[42]*x[45] - x[42]*x[60] - x[43]*x[46]
        - x[43]*x[61] - x[44]*x[47] - x[44]*x[62] + x[45]*x[48] - x[45]*x[63] + x[46]*x[49] - x[46]*x[64]
        + x[47]*x[50] - x[47]*x[65] + x[48]*x[51] - x[48]*x[66] + x[49]*x[52] - x[49]*x[67] + x[50]*x[53]
        - x[50]*x[68] - x[51]*x[69] - x[52]*x[70] - x[53]*x[71] + x[54]*x[57] + x[54]*x[69] - x[54]*x[72]
        + x[55]*x[58] + x[55]*x[70] - x[55]*x[73] + x[56]*x[59] + x[56]*x[71] - x[56]*x[74] - x[57]*x[60]
        - x[57]*x[75] - x[58]*x[61] - x[58]*x[76] - x[59]*x[62] - x[59]*x[77] - x[60]*x[63] - x[60]*x[78]
        - x[61]*x[64] - x[61]*x[79] - x[62]*x[65] - x[62]*x[80] - x[63]*x[66] - x[63]*x[81] - x[64]*x[67]
        - x[64]*x[82] - x[65]*x[68] - x[65]*x[83] + x[66]*x[69] + x[66]*x[84] + x[67]*x[70] + x[67]*x[85]
        + x[68]*x[71] + x[68]*x[86] + x[69]*x[87])
    t2 = m.Intermediate(x[70]*x[88] + x[71]*x[89] + x[72]*x[75] - x[72]*x[87] + x[72]*x[90] + x[73]*x[76] - x[73]*x[88]
        + x[73]*x[91] + x[74]*x[77] - x[74]*x[89] + x[74]*x[92] + x[75]*x[78] + x[75]*x[93] + x[76]*x[79]
        + x[76]*x[94] + x[77]*x[80] + x[77]*x[95] - x[78]*x[81] - x[78]*x[96] - x[79]*x[82] - x[79]*x[97]
        - x[80]*x[83] - x[80]*x[98] + x[81]*x[84] - x[81]*x[99] + x[82]*x[85] - x[82]*x[100] + x[83]*x[86]
        - x[83]*x[101] - x[84]*x[87] - x[84]*x[102] - x[85]*x[88] - x[85]*x[103] - x[86]*x[89]
        - x[86]*x[104] - x[87]*x[105] - x[88]*x[106] - x[89]*x[107] + x[90]*x[93] + x[90]*x[105]
        + x[91]*x[94] + x[91]*x[106] + x[92]*x[95] + x[92]*x[107] + x[93]*x[96] + x[94]*x[97]
        + x[95]*x[98] - x[96]*x[99] - x[97]*x[100] - x[98]*x[101] - x[99]*x[102] - x[100]*x[103]
        - x[101]*x[104] + x[102]*x[105] + x[103]*x[106] + x[104]*x[107])
    m.Minimize(t0 + t1 + t2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
