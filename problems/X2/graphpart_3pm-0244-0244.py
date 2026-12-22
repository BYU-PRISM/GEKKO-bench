"""graphpart_3pm-0244-0244

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  96 variables (96 integer), 32 equations, 0 slacks
Model:        96 variables, 32 constraints (32 equalities), 96 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -28.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_3pm-0244-0244.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(96)]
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
    t0 = m.Intermediate(x[0]*x[3] + x[0]*x[9] - x[0]*x[12] + x[0]*x[24] - x[0]*x[72] + x[1]*x[4] + x[1]*x[10] - x[1]*x[13]
        + x[1]*x[25] - x[1]*x[73] + x[2]*x[5] + x[2]*x[11] - x[2]*x[14] + x[2]*x[26] - x[2]*x[74]
        - x[3]*x[6] - x[3]*x[15] + x[3]*x[27] - x[3]*x[75] - x[4]*x[7] - x[4]*x[16] + x[4]*x[28]
        - x[4]*x[76] - x[5]*x[8] - x[5]*x[17] + x[5]*x[29] - x[5]*x[77] - x[6]*x[9] - x[6]*x[18]
        - x[6]*x[30] + x[6]*x[78] - x[7]*x[10] - x[7]*x[19] - x[7]*x[31] + x[7]*x[79] - x[8]*x[11]
        - x[8]*x[20] - x[8]*x[32] + x[8]*x[80] + x[9]*x[21] + x[9]*x[33] + x[9]*x[81] + x[10]*x[22]
        + x[10]*x[34] + x[10]*x[82] + x[11]*x[23] + x[11]*x[35] + x[11]*x[83] - x[12]*x[15] + x[12]*x[21]
        + x[12]*x[36] - x[12]*x[84] - x[13]*x[16] + x[13]*x[22] + x[13]*x[37] - x[13]*x[85] - x[14]*x[17]
        + x[14]*x[23] + x[14]*x[38] - x[14]*x[86] - x[15]*x[18] + x[15]*x[39] + x[15]*x[87] - x[16]*x[19]
        + x[16]*x[40] + x[16]*x[88] - x[17]*x[20] + x[17]*x[41] + x[17]*x[89] - x[18]*x[21] + x[18]*x[42]
        - x[18]*x[90] - x[19]*x[22] + x[19]*x[43] - x[19]*x[91] - x[20]*x[23] + x[20]*x[44] - x[20]*x[92]
        + x[21]*x[45] + x[21]*x[93])
    t1 = m.Intermediate(x[22]*x[46] + x[22]*x[94] + x[23]*x[47] + x[23]*x[95] + x[24]*x[27] - x[24]*x[33] + x[24]*x[36]
        - x[24]*x[48] + x[25]*x[28] - x[25]*x[34] + x[25]*x[37] - x[25]*x[49] + x[26]*x[29] - x[26]*x[35]
        + x[26]*x[38] - x[26]*x[50] - x[27]*x[30] + x[27]*x[39] + x[27]*x[51] - x[28]*x[31] + x[28]*x[40]
        + x[28]*x[52] - x[29]*x[32] + x[29]*x[41] + x[29]*x[53] + x[30]*x[33] + x[30]*x[42] - x[30]*x[54]
        + x[31]*x[34] + x[31]*x[43] - x[31]*x[55] + x[32]*x[35] + x[32]*x[44] - x[32]*x[56] - x[33]*x[45]
        - x[33]*x[57] - x[34]*x[46] - x[34]*x[58] - x[35]*x[47] - x[35]*x[59] - x[36]*x[39] + x[36]*x[45]
        - x[36]*x[60] - x[37]*x[40] + x[37]*x[46] - x[37]*x[61] - x[38]*x[41] + x[38]*x[47] - x[38]*x[62]
        - x[39]*x[42] - x[39]*x[63] - x[40]*x[43] - x[40]*x[64] - x[41]*x[44] - x[41]*x[65] - x[42]*x[45]
        - x[42]*x[66] - x[43]*x[46] - x[43]*x[67] - x[44]*x[47] - x[44]*x[68] + x[45]*x[69] + x[46]*x[70]
        + x[47]*x[71] + x[48]*x[51] + x[48]*x[57] + x[48]*x[60] - x[48]*x[72] + x[49]*x[52] + x[49]*x[58]
        + x[49]*x[61] - x[49]*x[73] + x[50]*x[53] + x[50]*x[59] + x[50]*x[62] - x[50]*x[74] + x[51]*x[54]
        - x[51]*x[63] - x[51]*x[75] + x[52]*x[55])
    t2 = m.Intermediate(x[53]*x[56] - x[52]*x[64] - x[52]*x[76] - x[53]*x[65] - x[53]*x[77] + x[54]*x[57] - x[54]*x[66]
        + x[54]*x[78] + x[55]*x[58] - x[55]*x[67] + x[55]*x[79] + x[56]*x[59] - x[56]*x[68] + x[56]*x[80]
        - x[57]*x[69] + x[57]*x[81] - x[58]*x[70] + x[58]*x[82] - x[59]*x[71] + x[59]*x[83] - x[60]*x[63]
        + x[60]*x[69] + x[60]*x[84] - x[61]*x[64] + x[61]*x[70] + x[61]*x[85] - x[62]*x[65] + x[62]*x[71]
        + x[62]*x[86] - x[63]*x[66] - x[63]*x[87] - x[64]*x[67] - x[64]*x[88] - x[65]*x[68] - x[65]*x[89]
        + x[66]*x[69] - x[66]*x[90] + x[67]*x[70] - x[67]*x[91] + x[68]*x[71] - x[68]*x[92] + x[69]*x[93]
        + x[70]*x[94] + x[71]*x[95] - x[72]*x[75] - x[72]*x[81] + x[72]*x[84] - x[73]*x[76] - x[73]*x[82]
        + x[73]*x[85] - x[74]*x[77] - x[74]*x[83] + x[74]*x[86] + x[75]*x[78] + x[75]*x[87] + x[76]*x[79]
        + x[76]*x[88] + x[77]*x[80] + x[77]*x[89] - x[78]*x[81] - x[78]*x[90] - x[79]*x[82] - x[79]*x[91]
        - x[80]*x[83] - x[80]*x[92] - x[81]*x[93] - x[82]*x[94] - x[83]*x[95] + x[84]*x[87] - x[84]*x[93]
        + x[85]*x[88] - x[85]*x[94] + x[86]*x[89] - x[86]*x[95] + x[87]*x[90] + x[88]*x[91] + x[89]*x[92]
        + x[90]*x[93] + x[91]*x[94] + x[92]*x[95])
    m.Minimize(t0 + t1 + t2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
