"""waterund08

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  135 variables (0 integer), 95 equations, 45 slacks
Model:        90 variables, 95 constraints (50 equalities), 175 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    164.4897747, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterund08.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(90)]
    m.Equation(x[0]*x[30] - 5*x[70] - x[5]*x[50] - x[10]*x[54] - x[15]*x[58] - x[20]*x[62] - x[25]*x[66] == 0)
    m.Equation(x[0]*x[31] - 2*x[75] - 4*x[80] - x[5]*x[51] - x[10]*x[55] - x[15]*x[59] - x[20]*x[63] - x[25]*x[67] == 0)
    m.Equation(x[0]*x[32] - 3*x[75] - x[5]*x[52] - x[10]*x[56] - x[15]*x[60] - x[20]*x[64] - x[25]*x[68] == 0)
    m.Equation(x[0]*x[33] - 2*x[70] - 2*x[75] - 3*x[80] - x[5]*x[53] - x[10]*x[57] - x[15]*x[61] - x[20]*x[65]
        - x[25]*x[69] == 0)
    m.Equation(x[1]*x[34] - 5*x[71] - x[6]*x[50] - x[11]*x[54] - x[16]*x[58] - x[21]*x[62] - x[26]*x[66] == 0)
    m.Equation(x[1]*x[35] - 2*x[76] - 4*x[81] - x[6]*x[51] - x[11]*x[55] - x[16]*x[59] - x[21]*x[63] - x[26]*x[67] == 0)
    m.Equation(x[1]*x[36] - 3*x[76] - x[6]*x[52] - x[11]*x[56] - x[16]*x[60] - x[21]*x[64] - x[26]*x[68] == 0)
    m.Equation(x[1]*x[37] - 2*x[71] - 2*x[76] - 3*x[81] - x[6]*x[53] - x[11]*x[57] - x[16]*x[61] - x[21]*x[65]
        - x[26]*x[69] == 0)
    m.Equation(x[2]*x[38] - 5*x[72] - x[7]*x[50] - x[12]*x[54] - x[17]*x[58] - x[22]*x[62] - x[27]*x[66] == 0)
    m.Equation(x[2]*x[39] - 2*x[77] - 4*x[82] - x[7]*x[51] - x[12]*x[55] - x[17]*x[59] - x[22]*x[63] - x[27]*x[67] == 0)
    m.Equation(x[2]*x[40] - 3*x[77] - x[7]*x[52] - x[12]*x[56] - x[17]*x[60] - x[22]*x[64] - x[27]*x[68] == 0)
    m.Equation(x[2]*x[41] - 2*x[72] - 2*x[77] - 3*x[82] - x[7]*x[53] - x[12]*x[57] - x[17]*x[61] - x[22]*x[65]
        - x[27]*x[69] == 0)
    m.Equation(x[3]*x[42] - 5*x[73] - x[8]*x[50] - x[13]*x[54] - x[18]*x[58] - x[23]*x[62] - x[28]*x[66] == 0)
    m.Equation(x[3]*x[43] - 2*x[78] - 4*x[83] - x[8]*x[51] - x[13]*x[55] - x[18]*x[59] - x[23]*x[63] - x[28]*x[67] == 0)
    m.Equation(x[3]*x[44] - 3*x[78] - x[8]*x[52] - x[13]*x[56] - x[18]*x[60] - x[23]*x[64] - x[28]*x[68] == 0)
    m.Equation(x[3]*x[45] - 2*x[73] - 2*x[78] - 3*x[83] - x[8]*x[53] - x[13]*x[57] - x[18]*x[61] - x[23]*x[65]
        - x[28]*x[69] == 0)
    m.Equation(x[4]*x[46] - 5*x[74] - x[9]*x[50] - x[14]*x[54] - x[19]*x[58] - x[24]*x[62] - x[29]*x[66] == 0)
    m.Equation(x[4]*x[47] - 2*x[79] - 4*x[84] - x[9]*x[51] - x[14]*x[55] - x[19]*x[59] - x[24]*x[63] - x[29]*x[67] == 0)
    m.Equation(x[4]*x[48] - 3*x[79] - x[9]*x[52] - x[14]*x[56] - x[19]*x[60] - x[24]*x[64] - x[29]*x[68] == 0)
    m.Equation(x[4]*x[49] - 2*x[74] - 2*x[79] - 3*x[84] - x[9]*x[53] - x[14]*x[57] - x[19]*x[61] - x[24]*x[65]
        - x[29]*x[69] == 0)
    m.Equation(-(x[0]*(x[50] - x[30])) == -1080)
    m.Equation(-(x[0]*(x[51] - x[31])) == -28296)
    m.Equation(-(x[0]*(x[52] - x[32])) == -2520)
    m.Equation(-(x[0]*(x[53] - x[33])) == -2016)
    m.Equation(-(x[1]*(x[54] - x[34])) == -3400)
    m.Equation(-(x[1]*(x[55] - x[35])) == -32300)
    m.Equation(-(x[1]*(x[56] - x[36])) == -4590)
    m.Equation(-(x[1]*(x[57] - x[37])) == -1122)
    m.Equation(-(x[2]*(x[58] - x[38])) == -5600)
    m.Equation(-(x[2]*(x[59] - x[39])) == -1400)
    m.Equation(-(x[2]*(x[60] - x[40])) == -11200)
    m.Equation(-(x[2]*(x[61] - x[41])) == -2408)
    m.Equation(-(x[3]*(x[62] - x[42])) == -3348)
    m.Equation(-(x[3]*(x[63] - x[43])) == -2108)
    m.Equation(-(x[3]*(x[64] - x[44])) == -1860)
    m.Equation(-(x[3]*(x[65] - x[45])) == -1364)
    m.Equation(-(x[4]*(x[66] - x[46])) == -1500)
    m.Equation(-(x[4]*(x[67] - x[47])) == -190000)
    m.Equation(-(x[4]*(x[68] - x[48])) == -1500)
    m.Equation(-(x[4]*(x[69] - x[49])) == -4425)
    m.Equation(x[0] - x[5] - x[10] - x[15] - x[20] - x[25] - x[70] - x[75] - x[80] == 0)
    m.Equation(x[1] - x[6] - x[11] - x[16] - x[21] - x[26] - x[71] - x[76] - x[81] == 0)
    m.Equation(x[2] - x[7] - x[12] - x[17] - x[22] - x[27] - x[72] - x[77] - x[82] == 0)
    m.Equation(x[3] - x[8] - x[13] - x[18] - x[23] - x[28] - x[73] - x[78] - x[83] == 0)
    m.Equation(x[4] - x[9] - x[14] - x[19] - x[24] - x[29] - x[74] - x[79] - x[84] == 0)
    m.Equation(x[0] - x[5] - x[6] - x[7] - x[8] - x[9] - x[85] == 0)
    m.Equation(x[1] - x[10] - x[11] - x[12] - x[13] - x[14] - x[86] == 0)
    m.Equation(x[2] - x[15] - x[16] - x[17] - x[18] - x[19] - x[87] == 0)
    m.Equation(x[3] - x[20] - x[21] - x[22] - x[23] - x[24] - x[88] == 0)
    m.Equation(x[4] - x[25] - x[26] - x[27] - x[28] - x[29] - x[89] == 0)
    m.Equation(x[30] <= 0)
    m.Equation(x[31] <= 7)
    m.Equation(x[32] <= 0)
    m.Equation(x[33] <= 12)
    m.Equation(x[34] <= 20)
    m.Equation(x[35] <= 300)
    m.Equation(x[36] <= 45)
    m.Equation(x[37] <= 34)
    m.Equation(x[38] <= 120)
    m.Equation(x[39] <= 20)
    m.Equation(x[40] <= 200)
    m.Equation(x[41] <= 56)
    m.Equation(x[42] <= 23)
    m.Equation(x[43] <= 43)
    m.Equation(x[44] <= 15)
    m.Equation(x[45] <= 123)
    m.Equation(x[46] <= 90)
    m.Equation(x[47] <= 400)
    m.Equation(x[48] <= 60)
    m.Equation(x[49] <= 57)
    m.Equation(x[50] <= 15)
    m.Equation(x[51] <= 400)
    m.Equation(x[52] <= 35)
    m.Equation(x[53] <= 40)
    m.Equation(x[54] <= 120)
    m.Equation(x[55] <= 1250)
    m.Equation(x[56] <= 180)
    m.Equation(x[57] <= 67)
    m.Equation(x[58] <= 220)
    m.Equation(x[59] <= 45)
    m.Equation(x[60] <= 400)
    m.Equation(x[61] <= 99)
    m.Equation(x[62] <= 50)
    m.Equation(x[63] <= 60)
    m.Equation(x[64] <= 30)
    m.Equation(x[65] <= 134)
    m.Equation(x[66] <= 150)
    m.Equation(x[67] <= 8000)
    m.Equation(x[68] <= 120)
    m.Equation(x[69] <= 234)
    m.Equation(x[0] <= 72)
    m.Equation(x[1] <= 34)
    m.Equation(x[2] <= 56)
    m.Equation(x[3] <= 124)
    m.Equation(x[4] <= 25)
    m.Minimize(x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77] + x[78] + x[79] + x[80] + x[81] + x[82]
        + x[83] + x[84])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
