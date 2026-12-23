"""graphpart_2pm-0055-0055

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  75 variables (75 integer), 25 equations, 0 slacks
Model:        75 variables, 25 constraints (25 equalities), 75 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -20.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_2pm-0055-0055.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(75)]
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
    t0 = m.Intermediate(x[0]*x[3] - x[0]*x[12] + x[0]*x[15] - x[0]*x[60] + x[1]*x[4] - x[1]*x[13] + x[1]*x[16] - x[1]*x[61]
        + x[2]*x[5] - x[2]*x[14] + x[2]*x[17] - x[2]*x[62] - x[3]*x[6] + x[3]*x[18] - x[3]*x[63]
        - x[4]*x[7] + x[4]*x[19] - x[4]*x[64] - x[5]*x[8] + x[5]*x[20] - x[5]*x[65] + x[6]*x[9]
        - x[6]*x[21] - x[6]*x[66] + x[7]*x[10] - x[7]*x[22] - x[7]*x[67] + x[8]*x[11] - x[8]*x[23]
        - x[8]*x[68] + x[9]*x[12] + x[9]*x[24] - x[9]*x[69] + x[10]*x[13] + x[10]*x[25] - x[10]*x[70]
        + x[11]*x[14] + x[11]*x[26] - x[11]*x[71] - x[12]*x[27] - x[12]*x[72] - x[13]*x[28] - x[13]*x[73]
        - x[14]*x[29] - x[14]*x[74] - x[15]*x[18] + x[15]*x[27] + x[15]*x[30] - x[16]*x[19] + x[16]*x[28]
        + x[16]*x[31] - x[17]*x[20] + x[17]*x[29] + x[17]*x[32] + x[18]*x[21] + x[18]*x[33] + x[19]*x[22]
        + x[19]*x[34] + x[20]*x[23] + x[20]*x[35] - x[21]*x[24] - x[21]*x[36] - x[22]*x[25] - x[22]*x[37]
        - x[23]*x[26] - x[23]*x[38] + x[24]*x[27] - x[24]*x[39] + x[25]*x[28] - x[25]*x[40] + x[26]*x[29]
        - x[26]*x[41] - x[27]*x[42] - x[28]*x[43] - x[29]*x[44] + x[30]*x[33] + x[30]*x[42] - x[30]*x[45]
        + x[31]*x[34] + x[31]*x[43])
    t1 = m.Intermediate(x[32]*x[35] - x[31]*x[46] + x[32]*x[44] - x[32]*x[47] - x[33]*x[36] + x[33]*x[48] - x[34]*x[37]
        + x[34]*x[49] - x[35]*x[38] + x[35]*x[50] - x[36]*x[39] - x[36]*x[51] - x[37]*x[40] - x[37]*x[52]
        - x[38]*x[41] - x[38]*x[53] + x[39]*x[42] - x[39]*x[54] + x[40]*x[43] - x[40]*x[55] + x[41]*x[44]
        - x[41]*x[56] + x[42]*x[57] + x[43]*x[58] + x[44]*x[59] - x[45]*x[48] + x[45]*x[57] - x[45]*x[60]
        - x[46]*x[49] + x[46]*x[58] - x[46]*x[61] - x[47]*x[50] + x[47]*x[59] - x[47]*x[62] + x[48]*x[51]
        + x[48]*x[63] + x[49]*x[52] + x[49]*x[64] + x[50]*x[53] + x[50]*x[65] + x[51]*x[54] - x[51]*x[66]
        + x[52]*x[55] - x[52]*x[67] + x[53]*x[56] - x[53]*x[68] - x[54]*x[57] - x[54]*x[69] - x[55]*x[58]
        - x[55]*x[70] - x[56]*x[59] - x[56]*x[71] + x[57]*x[72] + x[58]*x[73] + x[59]*x[74] + x[60]*x[63]
        + x[60]*x[72] + x[61]*x[64] + x[61]*x[73] + x[62]*x[65] + x[62]*x[74] + x[63]*x[66] + x[64]*x[67]
        + x[65]*x[68] - x[66]*x[69] - x[67]*x[70] - x[68]*x[71] + x[69]*x[72] + x[70]*x[73] + x[71]*x[74])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
