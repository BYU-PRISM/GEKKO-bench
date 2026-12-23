"""eigmaxa

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Find the largest eigenvalue of a symmetrix matrix. The problem is, given a symmetric matrix A,
              to find a unit vector q and scalar d such that A q = d q for which - d is
Type:         NLP, minimize
Solver size:  101 variables (0 integer), 101 equations, 0 slacks
Model:        101 variables, 101 constraints (101 equalities), 101 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -58.0, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       eigmaxa.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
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
    m.Equation(x[1]*x[0] - x[1] == 0)
    m.Equation(x[2]*x[0] - 2*x[2] == 0)
    m.Equation(x[3]*x[0] - 3*x[3] == 0)
    m.Equation(x[4]*x[0] - 4*x[4] == 0)
    m.Equation(x[5]*x[0] - 5*x[5] == 0)
    m.Equation(x[6]*x[0] - 6*x[6] == 0)
    m.Equation(x[7]*x[0] - 7*x[7] == 0)
    m.Equation(x[8]*x[0] - 8*x[8] == 0)
    m.Equation(x[9]*x[0] - 9*x[9] == 0)
    m.Equation(x[10]*x[0] - 10*x[10] == 0)
    m.Equation(x[11]*x[0] - 11*x[11] == 0)
    m.Equation(x[12]*x[0] - 12*x[12] == 0)
    m.Equation(x[13]*x[0] - 13*x[13] == 0)
    m.Equation(x[14]*x[0] - 14*x[14] == 0)
    m.Equation(x[15]*x[0] - 15*x[15] == 0)
    m.Equation(x[16]*x[0] - 16*x[16] == 0)
    m.Equation(x[17]*x[0] - 17*x[17] == 0)
    m.Equation(x[18]*x[0] - 18*x[18] == 0)
    m.Equation(x[19]*x[0] - 19*x[19] == 0)
    m.Equation(x[20]*x[0] - 20*x[20] == 0)
    m.Equation(x[21]*x[0] - 21*x[21] == 0)
    m.Equation(x[22]*x[0] - 22*x[22] == 0)
    m.Equation(x[23]*x[0] - 23*x[23] == 0)
    m.Equation(x[24]*x[0] - 24*x[24] == 0)
    m.Equation(x[25]*x[0] - 25*x[25] == 0)
    m.Equation(x[26]*x[0] - 26*x[26] == 0)
    m.Equation(x[27]*x[0] - 27*x[27] == 0)
    m.Equation(x[28]*x[0] - 28*x[28] == 0)
    m.Equation(x[29]*x[0] - 29*x[29] == 0)
    m.Equation(x[30]*x[0] - 30*x[30] == 0)
    m.Equation(x[31]*x[0] - 31*x[31] == 0)
    m.Equation(x[32]*x[0] - 32*x[32] == 0)
    m.Equation(x[33]*x[0] - 33*x[33] == 0)
    m.Equation(x[34]*x[0] - 34*x[34] == 0)
    m.Equation(x[35]*x[0] - 35*x[35] == 0)
    m.Equation(x[36]*x[0] - 36*x[36] == 0)
    m.Equation(x[37]*x[0] - 37*x[37] == 0)
    m.Equation(x[38]*x[0] - 38*x[38] == 0)
    m.Equation(x[39]*x[0] - 39*x[39] == 0)
    m.Equation(x[40]*x[0] - 40*x[40] == 0)
    m.Equation(x[41]*x[0] - 41*x[41] == 0)
    m.Equation(x[42]*x[0] - 42*x[42] == 0)
    m.Equation(x[43]*x[0] - 43*x[43] == 0)
    m.Equation(x[44]*x[0] - 44*x[44] == 0)
    m.Equation(x[45]*x[0] - 45*x[45] == 0)
    m.Equation(x[46]*x[0] - 46*x[46] == 0)
    m.Equation(x[47]*x[0] - 47*x[47] == 0)
    m.Equation(x[48]*x[0] - 48*x[48] == 0)
    m.Equation(x[49]*x[0] - 49*x[49] == 0)
    m.Equation(x[50]*x[0] - 50*x[50] == 0)
    m.Equation(x[51]*x[0] - 51*x[51] == 0)
    m.Equation(x[52]*x[0] - 52*x[52] == 0)
    m.Equation(x[53]*x[0] - 53*x[53] == 0)
    m.Equation(x[54]*x[0] - 54*x[54] == 0)
    m.Equation(x[55]*x[0] - 55*x[55] == 0)
    m.Equation(x[56]*x[0] - 56*x[56] == 0)
    m.Equation(x[57]*x[0] - 57*x[57] == 0)
    m.Equation(x[58]*x[0] - 58*x[58] == 0)
    m.Equation(x[59]*x[0] - 59*x[59] == 0)
    m.Equation(x[60]*x[0] - 60*x[60] == 0)
    m.Equation(x[61]*x[0] - 61*x[61] == 0)
    m.Equation(x[62]*x[0] - 62*x[62] == 0)
    m.Equation(x[63]*x[0] - 63*x[63] == 0)
    m.Equation(x[64]*x[0] - 64*x[64] == 0)
    m.Equation(x[65]*x[0] - 65*x[65] == 0)
    m.Equation(x[66]*x[0] - 66*x[66] == 0)
    m.Equation(x[67]*x[0] - 67*x[67] == 0)
    m.Equation(x[68]*x[0] - 68*x[68] == 0)
    m.Equation(x[69]*x[0] - 69*x[69] == 0)
    m.Equation(x[70]*x[0] - 70*x[70] == 0)
    m.Equation(x[71]*x[0] - 71*x[71] == 0)
    m.Equation(x[72]*x[0] - 72*x[72] == 0)
    m.Equation(x[73]*x[0] - 73*x[73] == 0)
    m.Equation(x[74]*x[0] - 74*x[74] == 0)
    m.Equation(x[75]*x[0] - 75*x[75] == 0)
    m.Equation(x[76]*x[0] - 76*x[76] == 0)
    m.Equation(x[77]*x[0] - 77*x[77] == 0)
    m.Equation(x[78]*x[0] - 78*x[78] == 0)
    m.Equation(x[79]*x[0] - 79*x[79] == 0)
    m.Equation(x[80]*x[0] - 80*x[80] == 0)
    m.Equation(x[81]*x[0] - 81*x[81] == 0)
    m.Equation(x[82]*x[0] - 82*x[82] == 0)
    m.Equation(x[83]*x[0] - 83*x[83] == 0)
    m.Equation(x[84]*x[0] - 84*x[84] == 0)
    m.Equation(x[85]*x[0] - 85*x[85] == 0)
    m.Equation(x[86]*x[0] - 86*x[86] == 0)
    m.Equation(x[87]*x[0] - 87*x[87] == 0)
    m.Equation(x[88]*x[0] - 88*x[88] == 0)
    m.Equation(x[89]*x[0] - 89*x[89] == 0)
    m.Equation(x[90]*x[0] - 90*x[90] == 0)
    m.Equation(x[91]*x[0] - 91*x[91] == 0)
    m.Equation(x[92]*x[0] - 92*x[92] == 0)
    m.Equation(x[93]*x[0] - 93*x[93] == 0)
    m.Equation(x[94]*x[0] - 94*x[94] == 0)
    m.Equation(x[95]*x[0] - 95*x[95] == 0)
    m.Equation(x[96]*x[0] - 96*x[96] == 0)
    m.Equation(x[97]*x[0] - 97*x[97] == 0)
    m.Equation(x[98]*x[0] - 98*x[98] == 0)
    m.Equation(x[99]*x[0] - 99*x[99] == 0)
    m.Equation(x[100]*x[0] - 100*x[100] == 0)
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
