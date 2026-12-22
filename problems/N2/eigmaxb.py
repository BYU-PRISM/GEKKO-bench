"""eigmaxb

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Find the largest eigenvalue of a symmetrix matrix. The problem is, given a symmetric matrix A,
              to find a unit vector q and scalar d such that A q = d q for which - d is
Type:         NLP, minimize
Solver size:  101 variables (0 integer), 101 equations, 0 slacks
Model:        101 variables, 101 constraints (101 equalities), 299 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -0.964300750203, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       eigmaxb.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0.1, lb=-1, ub=1) for _ in range(100)]
    t0 = m.Intermediate(x[1]*x[1] + x[2]*x[2] + x[3]*x[3] + x[4]*x[4] + x[5]*x[5] + x[6]*x[6] + x[7]*x[7] + x[8]*x[8]
        + x[9]*x[9] + x[10]*x[10] + x[11]*x[11] + x[12]*x[12] + x[13]*x[13] + x[14]*x[14] + x[15]*x[15]
        + x[16]*x[16] + x[17]*x[17] + x[18]*x[18] + x[19]*x[19] + x[20]*x[20] + x[21]*x[21] + x[22]*x[22]
        + x[23]*x[23] + x[24]*x[24] + x[25]*x[25] + x[26]*x[26] + x[27]*x[27] + x[28]*x[28] + x[29]*x[29]
        + x[30]*x[30] + x[31]*x[31] + x[32]*x[32] + x[33]*x[33] + x[34]*x[34] + x[35]*x[35] + x[36]*x[36]
        + x[37]*x[37] + x[38]*x[38] + x[39]*x[39] + x[40]*x[40] + x[41]*x[41] + x[42]*x[42] + x[43]*x[43]
        + x[44]*x[44] + x[45]*x[45] + x[46]*x[46] + x[47]*x[47] + x[48]*x[48] + x[49]*x[49] + x[50]*x[50]
        + x[51]*x[51] + x[52]*x[52] + x[53]*x[53] + x[54]*x[54] + x[55]*x[55] + x[56]*x[56] + x[57]*x[57]
        + x[58]*x[58] + x[59]*x[59] + x[60]*x[60] + x[61]*x[61] + x[62]*x[62] + x[63]*x[63] + x[64]*x[64]
        + x[65]*x[65] + x[66]*x[66] + x[67]*x[67] + x[68]*x[68] + x[69]*x[69] + x[70]*x[70] + x[71]*x[71]
        + x[72]*x[72] + x[73]*x[73] + x[74]*x[74] + x[75]*x[75] + x[76]*x[76] + x[77]*x[77] + x[78]*x[78]
        + x[79]*x[79] + x[80]*x[80])
    t1 = m.Intermediate(x[81]*x[81] + x[82]*x[82] + x[83]*x[83] + x[84]*x[84] + x[85]*x[85] + x[86]*x[86] + x[87]*x[87]
        + x[88]*x[88] + x[89]*x[89] + x[90]*x[90] + x[91]*x[91] + x[92]*x[92] + x[93]*x[93] + x[94]*x[94]
        + x[95]*x[95] + x[96]*x[96] + x[97]*x[97] + x[98]*x[98] + x[99]*x[99] + x[100]*x[100])
    m.Equation(t0 + t1 == 1)
    m.Equation(x[2] - 2*x[1] + x[1]*x[0] == 0)
    m.Equation(x[1] - 2*x[2] + x[3] + x[2]*x[0] == 0)
    m.Equation(x[2] - 2*x[3] + x[4] + x[3]*x[0] == 0)
    m.Equation(x[3] - 2*x[4] + x[5] + x[4]*x[0] == 0)
    m.Equation(x[4] - 2*x[5] + x[6] + x[5]*x[0] == 0)
    m.Equation(x[5] - 2*x[6] + x[7] + x[6]*x[0] == 0)
    m.Equation(x[6] - 2*x[7] + x[8] + x[7]*x[0] == 0)
    m.Equation(x[7] - 2*x[8] + x[9] + x[8]*x[0] == 0)
    m.Equation(x[8] - 2*x[9] + x[10] + x[9]*x[0] == 0)
    m.Equation(x[9] - 2*x[10] + x[11] + x[10]*x[0] == 0)
    m.Equation(x[10] - 2*x[11] + x[12] + x[11]*x[0] == 0)
    m.Equation(x[11] - 2*x[12] + x[13] + x[12]*x[0] == 0)
    m.Equation(x[12] - 2*x[13] + x[14] + x[13]*x[0] == 0)
    m.Equation(x[13] - 2*x[14] + x[15] + x[14]*x[0] == 0)
    m.Equation(x[14] - 2*x[15] + x[16] + x[15]*x[0] == 0)
    m.Equation(x[15] - 2*x[16] + x[17] + x[16]*x[0] == 0)
    m.Equation(x[16] - 2*x[17] + x[18] + x[17]*x[0] == 0)
    m.Equation(x[17] - 2*x[18] + x[19] + x[18]*x[0] == 0)
    m.Equation(x[18] - 2*x[19] + x[20] + x[19]*x[0] == 0)
    m.Equation(x[19] - 2*x[20] + x[21] + x[20]*x[0] == 0)
    m.Equation(x[20] - 2*x[21] + x[22] + x[21]*x[0] == 0)
    m.Equation(x[21] - 2*x[22] + x[23] + x[22]*x[0] == 0)
    m.Equation(x[22] - 2*x[23] + x[24] + x[23]*x[0] == 0)
    m.Equation(x[23] - 2*x[24] + x[25] + x[24]*x[0] == 0)
    m.Equation(x[24] - 2*x[25] + x[26] + x[25]*x[0] == 0)
    m.Equation(x[25] - 2*x[26] + x[27] + x[26]*x[0] == 0)
    m.Equation(x[26] - 2*x[27] + x[28] + x[27]*x[0] == 0)
    m.Equation(x[27] - 2*x[28] + x[29] + x[28]*x[0] == 0)
    m.Equation(x[28] - 2*x[29] + x[30] + x[29]*x[0] == 0)
    m.Equation(x[29] - 2*x[30] + x[31] + x[30]*x[0] == 0)
    m.Equation(x[30] - 2*x[31] + x[32] + x[31]*x[0] == 0)
    m.Equation(x[31] - 2*x[32] + x[33] + x[32]*x[0] == 0)
    m.Equation(x[32] - 2*x[33] + x[34] + x[33]*x[0] == 0)
    m.Equation(x[33] - 2*x[34] + x[35] + x[34]*x[0] == 0)
    m.Equation(x[34] - 2*x[35] + x[36] + x[35]*x[0] == 0)
    m.Equation(x[35] - 2*x[36] + x[37] + x[36]*x[0] == 0)
    m.Equation(x[36] - 2*x[37] + x[38] + x[37]*x[0] == 0)
    m.Equation(x[37] - 2*x[38] + x[39] + x[38]*x[0] == 0)
    m.Equation(x[38] - 2*x[39] + x[40] + x[39]*x[0] == 0)
    m.Equation(x[39] - 2*x[40] + x[41] + x[40]*x[0] == 0)
    m.Equation(x[40] - 2*x[41] + x[42] + x[41]*x[0] == 0)
    m.Equation(x[41] - 2*x[42] + x[43] + x[42]*x[0] == 0)
    m.Equation(x[42] - 2*x[43] + x[44] + x[43]*x[0] == 0)
    m.Equation(x[43] - 2*x[44] + x[45] + x[44]*x[0] == 0)
    m.Equation(x[44] - 2*x[45] + x[46] + x[45]*x[0] == 0)
    m.Equation(x[45] - 2*x[46] + x[47] + x[46]*x[0] == 0)
    m.Equation(x[46] - 2*x[47] + x[48] + x[47]*x[0] == 0)
    m.Equation(x[47] - 2*x[48] + x[49] + x[48]*x[0] == 0)
    m.Equation(x[48] - 2*x[49] + x[50] + x[49]*x[0] == 0)
    m.Equation(x[49] - 2*x[50] + x[51] + x[50]*x[0] == 0)
    m.Equation(x[50] - 2*x[51] + x[52] + x[51]*x[0] == 0)
    m.Equation(x[51] - 2*x[52] + x[53] + x[52]*x[0] == 0)
    m.Equation(x[52] - 2*x[53] + x[54] + x[53]*x[0] == 0)
    m.Equation(x[53] - 2*x[54] + x[55] + x[54]*x[0] == 0)
    m.Equation(x[54] - 2*x[55] + x[56] + x[55]*x[0] == 0)
    m.Equation(x[55] - 2*x[56] + x[57] + x[56]*x[0] == 0)
    m.Equation(x[56] - 2*x[57] + x[58] + x[57]*x[0] == 0)
    m.Equation(x[57] - 2*x[58] + x[59] + x[58]*x[0] == 0)
    m.Equation(x[58] - 2*x[59] + x[60] + x[59]*x[0] == 0)
    m.Equation(x[59] - 2*x[60] + x[61] + x[60]*x[0] == 0)
    m.Equation(x[60] - 2*x[61] + x[62] + x[61]*x[0] == 0)
    m.Equation(x[61] - 2*x[62] + x[63] + x[62]*x[0] == 0)
    m.Equation(x[62] - 2*x[63] + x[64] + x[63]*x[0] == 0)
    m.Equation(x[63] - 2*x[64] + x[65] + x[64]*x[0] == 0)
    m.Equation(x[64] - 2*x[65] + x[66] + x[65]*x[0] == 0)
    m.Equation(x[65] - 2*x[66] + x[67] + x[66]*x[0] == 0)
    m.Equation(x[66] - 2*x[67] + x[68] + x[67]*x[0] == 0)
    m.Equation(x[67] - 2*x[68] + x[69] + x[68]*x[0] == 0)
    m.Equation(x[68] - 2*x[69] + x[70] + x[69]*x[0] == 0)
    m.Equation(x[69] - 2*x[70] + x[71] + x[70]*x[0] == 0)
    m.Equation(x[70] - 2*x[71] + x[72] + x[71]*x[0] == 0)
    m.Equation(x[71] - 2*x[72] + x[73] + x[72]*x[0] == 0)
    m.Equation(x[72] - 2*x[73] + x[74] + x[73]*x[0] == 0)
    m.Equation(x[73] - 2*x[74] + x[75] + x[74]*x[0] == 0)
    m.Equation(x[74] - 2*x[75] + x[76] + x[75]*x[0] == 0)
    m.Equation(x[75] - 2*x[76] + x[77] + x[76]*x[0] == 0)
    m.Equation(x[76] - 2*x[77] + x[78] + x[77]*x[0] == 0)
    m.Equation(x[77] - 2*x[78] + x[79] + x[78]*x[0] == 0)
    m.Equation(x[78] - 2*x[79] + x[80] + x[79]*x[0] == 0)
    m.Equation(x[79] - 2*x[80] + x[81] + x[80]*x[0] == 0)
    m.Equation(x[80] - 2*x[81] + x[82] + x[81]*x[0] == 0)
    m.Equation(x[81] - 2*x[82] + x[83] + x[82]*x[0] == 0)
    m.Equation(x[82] - 2*x[83] + x[84] + x[83]*x[0] == 0)
    m.Equation(x[83] - 2*x[84] + x[85] + x[84]*x[0] == 0)
    m.Equation(x[84] - 2*x[85] + x[86] + x[85]*x[0] == 0)
    m.Equation(x[85] - 2*x[86] + x[87] + x[86]*x[0] == 0)
    m.Equation(x[86] - 2*x[87] + x[88] + x[87]*x[0] == 0)
    m.Equation(x[87] - 2*x[88] + x[89] + x[88]*x[0] == 0)
    m.Equation(x[88] - 2*x[89] + x[90] + x[89]*x[0] == 0)
    m.Equation(x[89] - 2*x[90] + x[91] + x[90]*x[0] == 0)
    m.Equation(x[90] - 2*x[91] + x[92] + x[91]*x[0] == 0)
    m.Equation(x[91] - 2*x[92] + x[93] + x[92]*x[0] == 0)
    m.Equation(x[92] - 2*x[93] + x[94] + x[93]*x[0] == 0)
    m.Equation(x[93] - 2*x[94] + x[95] + x[94]*x[0] == 0)
    m.Equation(x[94] - 2*x[95] + x[96] + x[95]*x[0] == 0)
    m.Equation(x[95] - 2*x[96] + x[97] + x[96]*x[0] == 0)
    m.Equation(x[96] - 2*x[97] + x[98] + x[97]*x[0] == 0)
    m.Equation(x[97] - 2*x[98] + x[99] + x[98]*x[0] == 0)
    m.Equation(x[98] - 2*x[99] + x[100] + x[99]*x[0] == 0)
    m.Equation(x[99] - 2*x[100] + x[100]*x[0] == 0)
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
