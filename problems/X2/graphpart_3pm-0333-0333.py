"""graphpart_3pm-0333-0333

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  81 variables (81 integer), 27 equations, 0 slacks
Model:        81 variables, 27 constraints (27 equalities), 81 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -26.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_3pm-0333-0333.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(81)]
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
    t0 = m.Intermediate(x[0]*x[9] - x[0]*x[3] - x[0]*x[6] + x[0]*x[18] - x[0]*x[27] - x[0]*x[54] - x[1]*x[4] - x[1]*x[7]
        + x[1]*x[10] + x[1]*x[19] - x[1]*x[28] - x[1]*x[55] - x[2]*x[5] - x[2]*x[8] + x[2]*x[11]
        + x[2]*x[20] - x[2]*x[29] - x[2]*x[56] - x[3]*x[6] - x[3]*x[12] + x[3]*x[21] - x[3]*x[30]
        - x[3]*x[57] - x[4]*x[7] - x[4]*x[13] + x[4]*x[22] - x[4]*x[31] - x[4]*x[58] - x[5]*x[8]
        - x[5]*x[14] + x[5]*x[23] - x[5]*x[32] - x[5]*x[59] + x[6]*x[15] + x[6]*x[24] + x[6]*x[33]
        - x[6]*x[60] + x[7]*x[16] + x[7]*x[25] + x[7]*x[34] - x[7]*x[61] + x[8]*x[17] + x[8]*x[26]
        + x[8]*x[35] - x[8]*x[62] - x[9]*x[12] + x[9]*x[15] - x[9]*x[18] + x[9]*x[36] - x[9]*x[63]
        - x[10]*x[13] + x[10]*x[16] - x[10]*x[19] + x[10]*x[37] - x[10]*x[64] - x[11]*x[14] + x[11]*x[17]
        - x[11]*x[20] + x[11]*x[38] - x[11]*x[65] + x[12]*x[15] - x[12]*x[21] - x[12]*x[39] + x[12]*x[66]
        + x[13]*x[16] - x[13]*x[22] - x[13]*x[40] + x[13]*x[67] + x[14]*x[17] - x[14]*x[23] - x[14]*x[41]
        + x[14]*x[68] + x[15]*x[24] + x[15]*x[42] + x[15]*x[69] + x[16]*x[25] + x[16]*x[43] + x[16]*x[70]
        + x[17]*x[26] + x[17]*x[44])
    t1 = m.Intermediate(x[17]*x[71] - x[18]*x[21] - x[18]*x[24] - x[18]*x[45] + x[18]*x[72] - x[19]*x[22] - x[19]*x[25]
        - x[19]*x[46] + x[19]*x[73] - x[20]*x[23] - x[20]*x[26] - x[20]*x[47] + x[20]*x[74] + x[21]*x[24]
        + x[21]*x[48] + x[21]*x[75] + x[22]*x[25] + x[22]*x[49] + x[22]*x[76] + x[23]*x[26] + x[23]*x[50]
        + x[23]*x[77] - x[24]*x[51] - x[24]*x[78] - x[25]*x[52] - x[25]*x[79] - x[26]*x[53] - x[26]*x[80]
        + x[27]*x[30] - x[27]*x[33] - x[27]*x[36] - x[27]*x[45] - x[27]*x[54] + x[28]*x[31] - x[28]*x[34]
        - x[28]*x[37] - x[28]*x[46] - x[28]*x[55] + x[29]*x[32] - x[29]*x[35] - x[29]*x[38] - x[29]*x[47]
        - x[29]*x[56] - x[30]*x[33] - x[30]*x[39] - x[30]*x[48] + x[30]*x[57] - x[31]*x[34] - x[31]*x[40]
        - x[31]*x[49] + x[31]*x[58] - x[32]*x[35] - x[32]*x[41] - x[32]*x[50] + x[32]*x[59] - x[33]*x[42]
        + x[33]*x[51] + x[33]*x[60] - x[34]*x[43] + x[34]*x[52] + x[34]*x[61] - x[35]*x[44] + x[35]*x[53]
        + x[35]*x[62] + x[36]*x[39] - x[36]*x[42] - x[36]*x[45] + x[36]*x[63] + x[37]*x[40] - x[37]*x[43]
        - x[37]*x[46] + x[37]*x[64] + x[38]*x[41] - x[38]*x[44] - x[38]*x[47] + x[38]*x[65] + x[39]*x[42]
        + x[39]*x[48] - x[39]*x[66] + x[40]*x[43])
    t2 = m.Intermediate(x[40]*x[49] - x[40]*x[67] + x[41]*x[44] + x[41]*x[50] - x[41]*x[68] - x[42]*x[51] + x[42]*x[69]
        - x[43]*x[52] + x[43]*x[70] - x[44]*x[53] + x[44]*x[71] + x[45]*x[48] + x[45]*x[51] + x[45]*x[72]
        + x[46]*x[49] + x[46]*x[52] + x[46]*x[73] + x[47]*x[50] + x[47]*x[53] + x[47]*x[74] + x[48]*x[51]
        + x[48]*x[75] + x[49]*x[52] + x[49]*x[76] + x[50]*x[53] + x[50]*x[77] - x[51]*x[78] - x[52]*x[79]
        - x[53]*x[80] + x[54]*x[57] + x[54]*x[60] - x[54]*x[63] + x[54]*x[72] + x[55]*x[58] + x[55]*x[61]
        - x[55]*x[64] + x[55]*x[73] + x[56]*x[59] + x[56]*x[62] - x[56]*x[65] + x[56]*x[74] - x[57]*x[60]
        - x[57]*x[66] + x[57]*x[75] - x[58]*x[61] - x[58]*x[67] + x[58]*x[76] - x[59]*x[62] - x[59]*x[68]
        + x[59]*x[77] + x[60]*x[69] - x[60]*x[78] + x[61]*x[70] - x[61]*x[79] + x[62]*x[71] - x[62]*x[80]
        - x[63]*x[66] - x[63]*x[69] + x[63]*x[72] - x[64]*x[67] - x[64]*x[70] + x[64]*x[73] - x[65]*x[68]
        - x[65]*x[71] + x[65]*x[74] + x[66]*x[69] - x[66]*x[75] + x[67]*x[70] - x[67]*x[76] + x[68]*x[71]
        - x[68]*x[77] - x[69]*x[78] - x[70]*x[79] - x[71]*x[80] + x[72]*x[75] + x[72]*x[78] + x[73]*x[76]
        + x[73]*x[79] + x[74]*x[77] + x[74]*x[80])
    t3 = m.Intermediate(x[75]*x[78] + x[76]*x[79] + x[77]*x[80])
    m.Minimize(t0 + t1 + t2 + t3)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
