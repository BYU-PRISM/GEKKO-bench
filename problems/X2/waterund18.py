"""waterund18

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  92 variables (0 integer), 64 equations, 32 slacks
Model:        60 variables, 64 constraints (32 equalities), 130 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    238.7333333, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterund18.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(60)]
    m.Equation(x[0]*x[15] - 2*x[43] - 250*x[56] - x[3]*x[27] - x[7]*x[31] - x[11]*x[35] == 0)
    m.Equation(x[0]*x[16] - 3*x[39] - x[43] - 180*x[56] - x[3]*x[28] - x[7]*x[32] - x[11]*x[36] == 0)
    m.Equation(x[0]*x[17] - x[47] - 90*x[56] - x[3]*x[29] - x[7]*x[33] - x[11]*x[37] == 0)
    m.Equation(x[0]*x[18] - 3*x[47] - 90*x[56] - x[3]*x[30] - x[7]*x[34] - x[11]*x[38] == 0)
    m.Equation(x[1]*x[19] - 2*x[44] - 250*x[57] - x[4]*x[27] - x[8]*x[31] - x[12]*x[35] == 0)
    m.Equation(x[1]*x[20] - 3*x[40] - x[44] - 180*x[57] - x[4]*x[28] - x[8]*x[32] - x[12]*x[36] == 0)
    m.Equation(x[1]*x[21] - x[48] - 90*x[57] - x[4]*x[29] - x[8]*x[33] - x[12]*x[37] == 0)
    m.Equation(x[1]*x[22] - 3*x[48] - 90*x[57] - x[4]*x[30] - x[8]*x[34] - x[12]*x[38] == 0)
    m.Equation(x[2]*x[23] - 2*x[45] - 250*x[58] - x[5]*x[27] - x[9]*x[31] - x[13]*x[35] == 0)
    m.Equation(x[2]*x[24] - 3*x[41] - x[45] - 180*x[58] - x[5]*x[28] - x[9]*x[32] - x[13]*x[36] == 0)
    m.Equation(x[2]*x[25] - x[49] - 90*x[58] - x[5]*x[29] - x[9]*x[33] - x[13]*x[37] == 0)
    m.Equation(x[2]*x[26] - 3*x[49] - 90*x[58] - x[5]*x[30] - x[9]*x[34] - x[13]*x[38] == 0)
    m.Equation(-(x[0]*(x[27] - x[15])) == -3690)
    m.Equation(-(x[0]*(x[28] - x[16])) == -3690)
    m.Equation(-(x[0]*(x[29] - x[17])) == -1230)
    m.Equation(-(x[0]*(x[30] - x[18])) == -3690)
    m.Equation(-(x[1]*(x[31] - x[19])) == -940)
    m.Equation(-(x[1]*(x[32] - x[20])) == -2350)
    m.Equation(-(x[1]*(x[33] - x[21])) == -1175)
    m.Equation(-(x[1]*(x[34] - x[22])) == -1880)
    m.Equation(-(x[2]*(x[35] - x[23])) == -12300)
    m.Equation(-(x[2]*(x[36] - x[24])) == -12300)
    m.Equation(-(x[2]*(x[37] - x[25])) == -6150)
    m.Equation(-(x[2]*(x[38] - x[26])) == -4920)
    m.Equation(-(2*x[46]) - 250*x[59] - x[6]*x[27] - x[10]*x[31] - x[14]*x[35] >= -34000)
    m.Equation(-(3*x[42]) - x[46] - 180*x[59] - x[6]*x[28] - x[10]*x[32] - x[14]*x[36] >= -13600)
    m.Equation(-x[50] - 90*x[59] - x[6]*x[29] - x[10]*x[33] - x[14]*x[37] >= -3400)
    m.Equation(-(3*x[50]) - 90*x[59] - x[6]*x[30] - x[10]*x[34] - x[14]*x[38] >= -10200)
    m.Equation(x[0] - x[3] - x[7] - x[11] - x[39] - x[43] - x[47] - x[56] == 0)
    m.Equation(x[1] - x[4] - x[8] - x[12] - x[40] - x[44] - x[48] - x[57] == 0)
    m.Equation(x[2] - x[5] - x[9] - x[13] - x[41] - x[45] - x[49] - x[58] == 0)
    m.Equation(-x[6] - x[10] - x[14] - x[42] - x[46] - x[50] - x[59] == -170)
    m.Equation(x[0] - x[3] - x[4] - x[5] - x[6] - x[52] == 0)
    m.Equation(x[1] - x[7] - x[8] - x[9] - x[10] - x[53] == 0)
    m.Equation(x[2] - x[11] - x[12] - x[13] - x[14] - x[54] == 0)
    m.Equation(-x[55] - x[56] - x[57] - x[58] - x[59] == -140)
    m.Equation(x[15] <= 20)
    m.Equation(x[16] <= 30)
    m.Equation(x[17] <= 20)
    m.Equation(x[18] <= 10)
    m.Equation(x[19] <= 50)
    m.Equation(x[20] <= 20)
    m.Equation(x[21] <= 20)
    m.Equation(x[22] <= 20)
    m.Equation(x[23] <= 100)
    m.Equation(x[24] <= 150)
    m.Equation(x[25] <= 30)
    m.Equation(x[26] <= 20)
    m.Equation(x[27] <= 50)
    m.Equation(x[28] <= 60)
    m.Equation(x[29] <= 30)
    m.Equation(x[30] <= 40)
    m.Equation(x[31] <= 70)
    m.Equation(x[32] <= 70)
    m.Equation(x[33] <= 45)
    m.Equation(x[34] <= 60)
    m.Equation(x[35] <= 200)
    m.Equation(x[36] <= 250)
    m.Equation(x[37] <= 80)
    m.Equation(x[38] <= 60)
    m.Equation(x[0] <= 123)
    m.Equation(x[1] <= 47)
    m.Equation(x[2] <= 123)
    m.Equation(x[51] <= 0)
    m.Minimize(x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
