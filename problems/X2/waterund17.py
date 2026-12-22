"""waterund17

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  106 variables (0 integer), 66 equations, 32 slacks
Model:        74 variables, 66 constraints (34 equalities), 167 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    157.0944444, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterund17.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(74)]
    m.Equation(x[0]*x[24] - 3*x[48] - 2*x[58] - 150*x[69] - x[4]*x[36] - x[9]*x[39] - x[14]*x[42] - x[19]*x[45] == 0)
    m.Equation(x[0]*x[25] - 2*x[53] - 4*x[58] - 800*x[69] - x[4]*x[37] - x[9]*x[40] - x[14]*x[43] - x[19]*x[46] == 0)
    m.Equation(x[0]*x[26] - 2*x[48] - 2*x[53] - 220*x[69] - x[4]*x[38] - x[9]*x[41] - x[14]*x[44] - x[19]*x[47] == 0)
    m.Equation(x[1]*x[27] - 3*x[49] - 2*x[59] - 150*x[70] - x[5]*x[36] - x[10]*x[39] - x[15]*x[42] - x[20]*x[45] == 0)
    m.Equation(x[1]*x[28] - 2*x[54] - 4*x[59] - 800*x[70] - x[5]*x[37] - x[10]*x[40] - x[15]*x[43] - x[20]*x[46] == 0)
    m.Equation(x[1]*x[29] - 2*x[49] - 2*x[54] - 220*x[70] - x[5]*x[38] - x[10]*x[41] - x[15]*x[44] - x[20]*x[47] == 0)
    m.Equation(x[2]*x[30] - 3*x[50] - 2*x[60] - 150*x[71] - x[6]*x[36] - x[11]*x[39] - x[16]*x[42] - x[21]*x[45] == 0)
    m.Equation(x[2]*x[31] - 2*x[55] - 4*x[60] - 800*x[71] - x[6]*x[37] - x[11]*x[40] - x[16]*x[43] - x[21]*x[46] == 0)
    m.Equation(x[2]*x[32] - 2*x[50] - 2*x[55] - 220*x[71] - x[6]*x[38] - x[11]*x[41] - x[16]*x[44] - x[21]*x[47] == 0)
    m.Equation(x[3]*x[33] - 3*x[51] - 2*x[61] - 150*x[72] - x[7]*x[36] - x[12]*x[39] - x[17]*x[42] - x[22]*x[45] == 0)
    m.Equation(x[3]*x[34] - 2*x[56] - 4*x[61] - 800*x[72] - x[7]*x[37] - x[12]*x[40] - x[17]*x[43] - x[22]*x[46] == 0)
    m.Equation(x[3]*x[35] - 2*x[51] - 2*x[56] - 220*x[72] - x[7]*x[38] - x[12]*x[41] - x[17]*x[44] - x[22]*x[47] == 0)
    m.Equation(-(x[0]*(x[36] - x[24])) == -6120)
    m.Equation(-(x[0]*(x[37] - x[25])) == -3096)
    m.Equation(-(x[0]*(x[38] - x[26])) == -1800)
    m.Equation(-(x[1]*(x[39] - x[27])) == -6400)
    m.Equation(-(x[1]*(x[40] - x[28])) == -60800)
    m.Equation(-(x[1]*(x[41] - x[29])) == -8640)
    m.Equation(-(x[2]*(x[42] - x[30])) == -5600)
    m.Equation(-(x[2]*(x[43] - x[31])) == -1400)
    m.Equation(-(x[2]*(x[44] - x[32])) == -11200)
    m.Equation(-(x[3]*(x[45] - x[33])) == -648)
    m.Equation(-(x[3]*(x[46] - x[34])) == -408)
    m.Equation(-(x[3]*(x[47] - x[35])) == -360)
    m.Equation(-(3*x[52]) - 2*x[62] - 150*x[73] - x[8]*x[36] - x[13]*x[39] - x[18]*x[42] - x[23]*x[45] >= -5850)
    m.Equation(-(2*x[57]) - 4*x[62] - 800*x[73] - x[8]*x[37] - x[13]*x[40] - x[18]*x[43] - x[23]*x[46] >= -26000)
    m.Equation(-(2*x[52]) - 2*x[57] - 220*x[73] - x[8]*x[38] - x[13]*x[41] - x[18]*x[44] - x[23]*x[47] >= -10400)
    m.Equation(x[0] - x[4] - x[9] - x[14] - x[19] - x[48] - x[53] - x[58] - x[69] == 0)
    m.Equation(x[1] - x[5] - x[10] - x[15] - x[20] - x[49] - x[54] - x[59] - x[70] == 0)
    m.Equation(x[2] - x[6] - x[11] - x[16] - x[21] - x[50] - x[55] - x[60] - x[71] == 0)
    m.Equation(x[3] - x[7] - x[12] - x[17] - x[22] - x[51] - x[56] - x[61] - x[72] == 0)
    m.Equation(-x[8] - x[13] - x[18] - x[23] - x[52] - x[57] - x[62] - x[73] == -65)
    m.Equation(x[0] - x[4] - x[5] - x[6] - x[7] - x[8] - x[64] == 0)
    m.Equation(x[1] - x[9] - x[10] - x[11] - x[12] - x[13] - x[65] == 0)
    m.Equation(x[2] - x[14] - x[15] - x[16] - x[17] - x[18] - x[66] == 0)
    m.Equation(x[3] - x[19] - x[20] - x[21] - x[22] - x[23] - x[67] == 0)
    m.Equation(-x[68] - x[69] - x[70] - x[71] - x[72] - x[73] == -75)
    m.Equation(x[24] <= 30)
    m.Equation(x[25] <= 37)
    m.Equation(x[26] <= 10)
    m.Equation(x[27] <= 20)
    m.Equation(x[28] <= 300)
    m.Equation(x[29] <= 45)
    m.Equation(x[30] <= 120)
    m.Equation(x[31] <= 20)
    m.Equation(x[32] <= 200)
    m.Equation(x[33] <= 23)
    m.Equation(x[34] <= 43)
    m.Equation(x[35] <= 15)
    m.Equation(x[36] <= 115)
    m.Equation(x[37] <= 80)
    m.Equation(x[38] <= 35)
    m.Equation(x[39] <= 120)
    m.Equation(x[40] <= 1250)
    m.Equation(x[41] <= 180)
    m.Equation(x[42] <= 220)
    m.Equation(x[43] <= 45)
    m.Equation(x[44] <= 400)
    m.Equation(x[45] <= 50)
    m.Equation(x[46] <= 60)
    m.Equation(x[47] <= 30)
    m.Equation(x[0] <= 72)
    m.Equation(x[1] <= 64)
    m.Equation(x[2] <= 56)
    m.Equation(x[3] <= 24)
    m.Equation(x[63] <= 0)
    m.Minimize(x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60]
        + x[61] + x[62])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
