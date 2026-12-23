"""markshare1

Set:          M1, MIPLIB 3
Application:  market sharing, very hard for its size
Type:         MILP, minimize
Solver size:  56 variables (50 integer), 6 equations, 0 slacks
Model:        56 variables, 6 constraints (6 equalities), 324 linear or quadratic nonzeros
Features:     mixed binary; equality constraints only; fixed variables
Reference:    1.0, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; not solved in the time limit
Source:       markshare1.gz
Also in:      M3/markshare1, M4/markshare1-2003
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    m.Equation(x[0] + x[1] + 25*x[12] + 35*x[13] + 14*x[14] + 76*x[15] + 58*x[16] + 10*x[17] + 20*x[18] + 51*x[19]
        + 58*x[20] + x[21] + 35*x[22] + 40*x[23] + 65*x[24] + 59*x[25] + 24*x[26] + 44*x[27] + x[28]
        + 93*x[29] + 24*x[30] + 68*x[31] + 38*x[32] + 64*x[33] + 93*x[34] + 14*x[35] + 83*x[36] + 6*x[37]
        + 58*x[38] + 14*x[39] + 71*x[40] + 17*x[41] + 18*x[42] + 8*x[43] + 57*x[44] + 48*x[45] + 35*x[46]
        + 13*x[47] + 47*x[48] + 46*x[49] + 8*x[50] + 82*x[51] + 51*x[52] + 49*x[53] + 85*x[54] + 66*x[55]
        + 45*x[56] + 99*x[57] + 21*x[58] + 75*x[59] + 78*x[60] + 43*x[61] == 1116)
    m.Equation(x[2] + x[3] + 97*x[12] + 64*x[13] + 24*x[14] + 63*x[15] + 58*x[16] + 45*x[17] + 20*x[18] + 71*x[19]
        + 32*x[20] + 7*x[21] + 28*x[22] + 77*x[23] + 95*x[24] + 96*x[25] + 70*x[26] + 22*x[27] + 93*x[28]
        + 32*x[29] + 17*x[30] + 56*x[31] + 74*x[32] + 62*x[33] + 94*x[34] + 9*x[35] + 92*x[36] + 90*x[37]
        + 40*x[38] + 45*x[39] + 84*x[40] + 62*x[41] + 62*x[42] + 34*x[43] + 21*x[44] + 2*x[45] + 75*x[46]
        + 42*x[47] + 75*x[48] + 29*x[49] + 4*x[50] + 64*x[51] + 80*x[52] + 17*x[53] + 55*x[54] + 73*x[55]
        + 23*x[56] + 13*x[57] + 91*x[58] + 70*x[59] + 73*x[60] + 28*x[61] == 1325)
    m.Equation(x[4] + x[5] + 95*x[12] + 71*x[13] + 19*x[14] + 15*x[15] + 66*x[16] + 76*x[17] + 4*x[18] + 50*x[19]
        + 50*x[20] + 97*x[21] + 83*x[22] + 14*x[23] + 27*x[24] + 14*x[25] + 34*x[26] + 9*x[27] + 99*x[28]
        + 62*x[29] + 92*x[30] + 39*x[31] + 56*x[32] + 53*x[33] + 91*x[34] + 81*x[35] + 46*x[36] + 94*x[37]
        + 76*x[38] + 53*x[39] + 58*x[40] + 23*x[41] + 15*x[42] + 63*x[43] + 2*x[44] + 31*x[45] + 55*x[46]
        + 71*x[47] + 97*x[48] + 71*x[49] + 55*x[50] + 8*x[51] + 57*x[52] + 14*x[53] + 76*x[54] + x[55]
        + 46*x[56] + 87*x[57] + 22*x[58] + 97*x[59] + 99*x[60] + 92*x[61] == 1353)
    m.Equation(x[6] + x[7] + x[12] + 27*x[13] + 46*x[14] + 48*x[15] + 66*x[16] + 58*x[17] + 52*x[18] + 6*x[19]
        + 14*x[20] + 26*x[21] + 55*x[22] + 61*x[23] + 60*x[24] + 3*x[25] + 33*x[26] + 99*x[27] + 36*x[28]
        + 55*x[29] + 70*x[30] + 73*x[31] + 70*x[32] + 38*x[33] + 66*x[34] + 39*x[35] + 43*x[36] + 63*x[37]
        + 88*x[38] + 47*x[39] + 18*x[40] + 73*x[41] + 40*x[42] + 91*x[43] + 96*x[44] + 49*x[45] + 13*x[46]
        + 27*x[47] + 22*x[48] + 71*x[49] + 99*x[50] + 66*x[51] + 57*x[52] + x[53] + 54*x[54] + 35*x[55]
        + 52*x[56] + 66*x[57] + 26*x[58] + x[59] + 26*x[60] + 12*x[61] == 1169)
    m.Equation(x[8] + x[9] + 3*x[12] + 94*x[13] + 51*x[14] + 4*x[15] + 25*x[16] + 46*x[17] + 30*x[18] + 2*x[19]
        + 89*x[20] + 65*x[21] + 28*x[22] + 46*x[23] + 36*x[24] + 53*x[25] + 30*x[26] + 73*x[27] + 37*x[28]
        + 60*x[29] + 21*x[30] + 41*x[31] + 2*x[32] + 21*x[33] + 93*x[34] + 82*x[35] + 16*x[36] + 97*x[37]
        + 75*x[38] + 50*x[39] + 13*x[40] + 43*x[41] + 45*x[42] + 64*x[43] + 78*x[44] + 78*x[45] + 6*x[46]
        + 35*x[47] + 72*x[48] + 31*x[49] + 28*x[50] + 56*x[51] + 60*x[52] + 23*x[53] + 70*x[54] + 46*x[55]
        + 88*x[56] + 20*x[57] + 69*x[58] + 13*x[59] + 40*x[60] + 73*x[61] == 1160)
    m.Equation(x[10] + x[11] + 69*x[12] + 72*x[13] + 94*x[14] + 56*x[15] + 90*x[16] + 20*x[17] + 56*x[18] + 50*x[19]
        + 79*x[20] + 59*x[21] + 36*x[22] + 24*x[23] + 42*x[24] + 9*x[25] + 29*x[26] + 68*x[27] + 10*x[28]
        + x[29] + 44*x[30] + 74*x[31] + 61*x[32] + 37*x[33] + 71*x[34] + 63*x[35] + 44*x[36] + 77*x[37]
        + 57*x[38] + 46*x[39] + 51*x[40] + 43*x[41] + 4*x[42] + 85*x[43] + 59*x[44] + 7*x[45] + 25*x[46]
        + 46*x[47] + 25*x[48] + 70*x[49] + 78*x[50] + 88*x[51] + 20*x[52] + 40*x[53] + 40*x[54] + 16*x[55]
        + 3*x[56] + 3*x[57] + 5*x[58] + 77*x[59] + 88*x[60] + 16*x[61] == 1163)
    m.Minimize(x[0] - x[1] + x[2] - x[3] + x[4] - x[5] + x[6] - x[7] + x[8] - x[9] + x[10] - x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
