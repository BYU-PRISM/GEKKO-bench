"""hybriddynamic_var

Set:          X2, MINLPLib
Application:  Hybrid Dynamic Systems
Type:         MINLP, minimize
Solver size:  119 variables (10 integer), 100 equations, 40 slacks
Model:        79 variables, 100 constraints (60 equalities), 225 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; fixed variables
Reference:    1.536415162, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       hybriddynamic_var.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.2, lb=0.16, ub=0.24) for _ in range(10)]
    x += [m.Var(0) for _ in range(10)]
    x += [m.Var(-2, lb=-2, ub=2) for _ in range(10)]
    x.append(m.Var(1))
    x += [m.Var(-1, lb=-1, ub=1) for _ in range(10)]
    x.append(m.Param(-2))
    x += [m.Var(-2) for _ in range(9)]
    x.append(m.Param(0))
    x += [m.Var(1) for _ in range(19)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(x[20] - x[41] - x[0]*x[10] == 0)
    m.Equation(x[21] - x[42] - x[1]*x[11] == 0)
    m.Equation(x[22] - x[43] - x[2]*x[12] == 0)
    m.Equation(x[23] - x[44] - x[3]*x[13] == 0)
    m.Equation(x[24] - x[45] - x[4]*x[14] == 0)
    m.Equation(x[25] - x[46] - x[5]*x[15] == 0)
    m.Equation(x[26] - x[47] - x[6]*x[16] == 0)
    m.Equation(x[27] - x[48] - x[7]*x[17] == 0)
    m.Equation(x[28] - x[49] - x[8]*x[18] == 0)
    m.Equation(x[29] - x[50] - x[9]*x[19] == 0)
    m.Equation(x[42] - x[41] - x[0]*x[10] == 0)
    m.Equation(x[43] - x[42] - x[1]*x[11] == 0)
    m.Equation(x[44] - x[43] - x[2]*x[12] == 0)
    m.Equation(x[45] - x[44] - x[3]*x[13] == 0)
    m.Equation(x[46] - x[45] - x[4]*x[14] == 0)
    m.Equation(x[47] - x[46] - x[5]*x[15] == 0)
    m.Equation(x[48] - x[47] - x[6]*x[16] == 0)
    m.Equation(x[49] - x[48] - x[7]*x[17] == 0)
    m.Equation(x[50] - x[49] - x[8]*x[18] == 0)
    m.Equation(x[30] - x[50] - x[9]*x[19] == 0)
    m.Equation(x[61] - x[0] - x[51] == 0)
    m.Equation(x[62] - x[1] - x[52] == 0)
    m.Equation(x[63] - x[2] - x[53] == 0)
    m.Equation(x[64] - x[3] - x[54] == 0)
    m.Equation(x[65] - x[4] - x[55] == 0)
    m.Equation(x[66] - x[5] - x[56] == 0)
    m.Equation(x[67] - x[6] - x[57] == 0)
    m.Equation(x[68] - x[7] - x[58] == 0)
    m.Equation(x[69] - x[8] - x[59] == 0)
    m.Equation(x[70] - x[9] - x[60] == 0)
    m.Equation(x[31] - 2*x[71] == -1)
    m.Equation(x[32] - 2*x[72] == -1)
    m.Equation(x[33] - 2*x[73] == -1)
    m.Equation(x[34] - 2*x[74] == -1)
    m.Equation(x[35] - 2*x[75] == -1)
    m.Equation(x[36] - 2*x[76] == -1)
    m.Equation(x[37] - 2*x[77] == -1)
    m.Equation(x[38] - 2*x[78] == -1)
    m.Equation(x[39] - 2*x[79] == -1)
    m.Equation(x[40] - 2*x[80] == -1)
    m.Equation(2*x[71] - x[20] <= 2)
    m.Equation(2*x[72] - x[21] <= 2)
    m.Equation(2*x[73] - x[22] <= 2)
    m.Equation(2*x[74] - x[23] <= 2)
    m.Equation(2*x[75] - x[24] <= 2)
    m.Equation(2*x[76] - x[25] <= 2)
    m.Equation(2*x[77] - x[26] <= 2)
    m.Equation(2*x[78] - x[27] <= 2)
    m.Equation(2*x[79] - x[28] <= 2)
    m.Equation(2*x[80] - x[29] <= 2)
    m.Equation(2*x[71] - x[20] >= 0)
    m.Equation(2*x[72] - x[21] >= 0)
    m.Equation(2*x[73] - x[22] >= 0)
    m.Equation(2*x[74] - x[23] >= 0)
    m.Equation(2*x[75] - x[24] >= 0)
    m.Equation(2*x[76] - x[25] >= 0)
    m.Equation(2*x[77] - x[26] >= 0)
    m.Equation(2*x[78] - x[27] >= 0)
    m.Equation(2*x[79] - x[28] >= 0)
    m.Equation(2*x[80] - x[29] >= 0)
    m.Equation(2*x[71] <= 2)
    m.Equation(2*x[72] - x[20] <= 2)
    m.Equation(2*x[73] - x[21] <= 2)
    m.Equation(2*x[74] - x[22] <= 2)
    m.Equation(2*x[75] - x[23] <= 2)
    m.Equation(2*x[76] - x[24] <= 2)
    m.Equation(2*x[77] - x[25] <= 2)
    m.Equation(2*x[78] - x[26] <= 2)
    m.Equation(2*x[79] - x[27] <= 2)
    m.Equation(2*x[80] - x[28] <= 2)
    m.Equation(2*x[71] >= 0)
    m.Equation(2*x[72] - x[20] >= 0)
    m.Equation(2*x[73] - x[21] >= 0)
    m.Equation(2*x[74] - x[22] >= 0)
    m.Equation(2*x[75] - x[23] >= 0)
    m.Equation(2*x[76] - x[24] >= 0)
    m.Equation(2*x[77] - x[25] >= 0)
    m.Equation(2*x[78] - x[26] >= 0)
    m.Equation(2*x[79] - x[27] >= 0)
    m.Equation(2*x[80] - x[28] >= 0)
    m.Equation(x[52] - x[0] - x[51] == 0)
    m.Equation(x[53] - x[1] - x[52] == 0)
    m.Equation(x[54] - x[2] - x[53] == 0)
    m.Equation(x[55] - x[3] - x[54] == 0)
    m.Equation(x[56] - x[4] - x[55] == 0)
    m.Equation(x[57] - x[5] - x[56] == 0)
    m.Equation(x[58] - x[6] - x[57] == 0)
    m.Equation(x[59] - x[7] - x[58] == 0)
    m.Equation(x[60] - x[8] - x[59] == 0)
    m.Equation(x[10] + x[31] == 2)
    m.Equation(x[11] + x[32] == 2)
    m.Equation(x[12] + x[33] == 2)
    m.Equation(x[13] + x[34] == 2)
    m.Equation(x[14] + x[35] == 2)
    m.Equation(x[15] + x[36] == 2)
    m.Equation(x[16] + x[37] == 2)
    m.Equation(x[17] + x[38] == 2)
    m.Equation(x[18] + x[39] == 2)
    m.Equation(x[19] + x[40] == 2)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] == 2)
    m.Minimize((x[30] - 1.66666666666667)**2 + x[20]**2*x[0] + x[21]**2*x[1] + x[22]**2*x[2] + x[23]**2*x[3]
        + x[24]**2*x[4] + x[25]**2*x[5] + x[26]**2*x[6] + x[27]**2*x[7] + x[28]**2*x[8] + x[29]**2*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
