"""waterund11

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  96 variables (0 integer), 64 equations, 32 slacks
Model:        64 variables, 64 constraints (32 equalities), 170 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    104.8861471, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       waterund11.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(64)]
    m.Equation(x[0]*x[15] - 2*x[39] - 3*x[43] - 4*x[47] - 623*x[60] - x[3]*x[27] - x[7]*x[31] - x[11]*x[35] == 0)
    m.Equation(x[0]*x[16] - 2*x[43] - 5*x[47] - 2*x[51] - 904*x[60] - x[3]*x[28] - x[7]*x[32] - x[11]*x[36] == 0)
    m.Equation(x[0]*x[17] - 6*x[39] - 2*x[47] - x[51] - 846*x[60] - x[3]*x[29] - x[7]*x[33] - x[11]*x[37] == 0)
    m.Equation(x[0]*x[18] - 5*x[39] - 3*x[43] - x[47] - 3*x[51] - 611*x[60] - x[3]*x[30] - x[7]*x[34] - x[11]*x[38] == 0)
    m.Equation(x[1]*x[19] - 2*x[40] - 3*x[44] - 4*x[48] - 623*x[61] - x[4]*x[27] - x[8]*x[31] - x[12]*x[35] == 0)
    m.Equation(x[1]*x[20] - 2*x[44] - 5*x[48] - 2*x[52] - 904*x[61] - x[4]*x[28] - x[8]*x[32] - x[12]*x[36] == 0)
    m.Equation(x[1]*x[21] - 6*x[40] - 2*x[48] - x[52] - 846*x[61] - x[4]*x[29] - x[8]*x[33] - x[12]*x[37] == 0)
    m.Equation(x[1]*x[22] - 5*x[40] - 3*x[44] - x[48] - 3*x[52] - 611*x[61] - x[4]*x[30] - x[8]*x[34] - x[12]*x[38] == 0)
    m.Equation(x[2]*x[23] - 2*x[41] - 3*x[45] - 4*x[49] - 623*x[62] - x[5]*x[27] - x[9]*x[31] - x[13]*x[35] == 0)
    m.Equation(x[2]*x[24] - 2*x[45] - 5*x[49] - 2*x[53] - 904*x[62] - x[5]*x[28] - x[9]*x[32] - x[13]*x[36] == 0)
    m.Equation(x[2]*x[25] - 6*x[41] - 2*x[49] - x[53] - 846*x[62] - x[5]*x[29] - x[9]*x[33] - x[13]*x[37] == 0)
    m.Equation(x[2]*x[26] - 5*x[41] - 3*x[45] - x[49] - 3*x[53] - 611*x[62] - x[5]*x[30] - x[9]*x[34] - x[13]*x[38] == 0)
    m.Equation(-(x[0]*(x[27] - x[15])) == -18598)
    m.Equation(-(x[0]*(x[28] - x[16])) == -3672)
    m.Equation(-(x[0]*(x[29] - x[17])) == -7582)
    m.Equation(-(x[0]*(x[30] - x[18])) == -11662)
    m.Equation(-(x[1]*(x[31] - x[19])) == -1776)
    m.Equation(-(x[1]*(x[32] - x[20])) == -576)
    m.Equation(-(x[1]*(x[33] - x[21])) == -4236)
    m.Equation(-(x[1]*(x[34] - x[22])) == -2724)
    m.Equation(-(x[2]*(x[35] - x[23])) == -5130)
    m.Equation(-(x[2]*(x[36] - x[24])) == -14310)
    m.Equation(-(x[2]*(x[37] - x[25])) == -1035)
    m.Equation(-(x[2]*(x[38] - x[26])) == -33975)
    m.Equation(-(2*x[42]) - 3*x[46] - 4*x[50] - 623*x[63] - x[6]*x[27] - x[10]*x[31] - x[14]*x[35] >= -13015)
    m.Equation(-(2*x[46]) - 5*x[50] - 2*x[54] - 904*x[63] - x[6]*x[28] - x[10]*x[32] - x[14]*x[36] >= -69160)
    m.Equation(-(6*x[42]) - 2*x[50] - x[54] - 846*x[63] - x[6]*x[29] - x[10]*x[33] - x[14]*x[37] >= -65265)
    m.Equation(-(5*x[42]) - 3*x[46] - x[50] - 3*x[54] - 611*x[63] - x[6]*x[30] - x[10]*x[34] - x[14]*x[38] >= -48260)
    m.Equation(x[0] - x[3] - x[7] - x[11] - x[39] - x[43] - x[47] - x[51] - x[60] == 0)
    m.Equation(x[1] - x[4] - x[8] - x[12] - x[40] - x[44] - x[48] - x[52] - x[61] == 0)
    m.Equation(x[2] - x[5] - x[9] - x[13] - x[41] - x[45] - x[49] - x[53] - x[62] == 0)
    m.Equation(-x[6] - x[10] - x[14] - x[42] - x[46] - x[50] - x[54] - x[63] == -95)
    m.Equation(x[0] - x[3] - x[4] - x[5] - x[6] - x[56] == 0)
    m.Equation(x[1] - x[7] - x[8] - x[9] - x[10] - x[57] == 0)
    m.Equation(x[2] - x[11] - x[12] - x[13] - x[14] - x[58] == 0)
    m.Equation(-x[59] - x[60] - x[61] - x[62] - x[63] == -50)
    m.Equation(x[15] <= 326)
    m.Equation(x[16] <= 842)
    m.Equation(x[17] <= 733)
    m.Equation(x[18] <= 214)
    m.Equation(x[19] <= 751)
    m.Equation(x[20] <= 963)
    m.Equation(x[21] <= 337)
    m.Equation(x[22] <= 762)
    m.Equation(x[23] <= 837)
    m.Equation(x[24] <= 695)
    m.Equation(x[25] <= 991)
    m.Equation(x[26] <= 180)
    m.Equation(x[27] <= 873)
    m.Equation(x[28] <= 950)
    m.Equation(x[29] <= 956)
    m.Equation(x[30] <= 557)
    m.Equation(x[31] <= 899)
    m.Equation(x[32] <= 1011)
    m.Equation(x[33] <= 690)
    m.Equation(x[34] <= 989)
    m.Equation(x[35] <= 951)
    m.Equation(x[36] <= 1013)
    m.Equation(x[37] <= 1014)
    m.Equation(x[38] <= 935)
    m.Equation(x[0] <= 34)
    m.Equation(x[1] <= 12)
    m.Equation(x[2] <= 45)
    m.Equation(x[55] <= 0)
    m.Minimize(x[39] + x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51]
        + x[52] + x[53] + x[54])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
