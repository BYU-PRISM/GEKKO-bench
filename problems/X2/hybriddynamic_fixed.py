"""hybriddynamic_fixed

Set:          X2, MINLPLib
Application:  Hybrid Dynamic Systems
Type:         MIQP, minimize
Solver size:  89 variables (10 integer), 79 equations, 20 slacks
Model:        69 variables, 79 constraints (59 equalities), 178 linear or quadratic nonzeros
Features:     convex; mixed binary; fixed variables
Reference:    1.473777778, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       hybriddynamic_fixed.nl
Also in:      X3/hybriddynamic_fixed
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(-2, lb=-2, ub=2) for _ in range(10)]
    x.append(m.Var(1))
    x += [m.Var(-1, lb=-1, ub=1) for _ in range(10)]
    x.append(m.Param(-2))
    x += [m.Var(-2) for _ in range(9)]
    x.append(m.Param(0))
    x += [m.Var(1) for _ in range(19)]
    x += [m.Var(0) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(x[41] - x[31] == 0.2)
    m.Equation(x[42] - x[32] == 0.2)
    m.Equation(x[43] - x[33] == 0.2)
    m.Equation(x[44] - x[34] == 0.2)
    m.Equation(x[45] - x[35] == 0.2)
    m.Equation(x[46] - x[36] == 0.2)
    m.Equation(x[47] - x[37] == 0.2)
    m.Equation(x[48] - x[38] == 0.2)
    m.Equation(x[49] - x[39] == 0.2)
    m.Equation(x[50] - x[40] == 0.2)
    m.Equation(x[0] - x[21] - 0.2*x[51] == 0)
    m.Equation(x[1] - x[22] - 0.2*x[52] == 0)
    m.Equation(x[2] - x[23] - 0.2*x[53] == 0)
    m.Equation(x[3] - x[24] - 0.2*x[54] == 0)
    m.Equation(x[4] - x[25] - 0.2*x[55] == 0)
    m.Equation(x[5] - x[26] - 0.2*x[56] == 0)
    m.Equation(x[6] - x[27] - 0.2*x[57] == 0)
    m.Equation(x[7] - x[28] - 0.2*x[58] == 0)
    m.Equation(x[8] - x[29] - 0.2*x[59] == 0)
    m.Equation(x[9] - x[30] - 0.2*x[60] == 0)
    m.Equation(x[11] - 2*x[61] == -1)
    m.Equation(x[12] - 2*x[62] == -1)
    m.Equation(x[13] - 2*x[63] == -1)
    m.Equation(x[14] - 2*x[64] == -1)
    m.Equation(x[15] - 2*x[65] == -1)
    m.Equation(x[16] - 2*x[66] == -1)
    m.Equation(x[17] - 2*x[67] == -1)
    m.Equation(x[18] - 2*x[68] == -1)
    m.Equation(x[19] - 2*x[69] == -1)
    m.Equation(x[20] - 2*x[70] == -1)
    m.Equation(2*x[61] - x[0] <= 2)
    m.Equation(2*x[62] - x[1] <= 2)
    m.Equation(2*x[63] - x[2] <= 2)
    m.Equation(2*x[64] - x[3] <= 2)
    m.Equation(2*x[65] - x[4] <= 2)
    m.Equation(2*x[66] - x[5] <= 2)
    m.Equation(2*x[67] - x[6] <= 2)
    m.Equation(2*x[68] - x[7] <= 2)
    m.Equation(2*x[69] - x[8] <= 2)
    m.Equation(2*x[70] - x[9] <= 2)
    m.Equation(2*x[61] - x[0] >= 0)
    m.Equation(2*x[62] - x[1] >= 0)
    m.Equation(2*x[63] - x[2] >= 0)
    m.Equation(2*x[64] - x[3] >= 0)
    m.Equation(2*x[65] - x[4] >= 0)
    m.Equation(2*x[66] - x[5] >= 0)
    m.Equation(2*x[67] - x[6] >= 0)
    m.Equation(2*x[68] - x[7] >= 0)
    m.Equation(2*x[69] - x[8] >= 0)
    m.Equation(2*x[70] - x[9] >= 0)
    m.Equation(x[32] - x[31] == 0.2)
    m.Equation(x[33] - x[32] == 0.2)
    m.Equation(x[34] - x[33] == 0.2)
    m.Equation(x[35] - x[34] == 0.2)
    m.Equation(x[36] - x[35] == 0.2)
    m.Equation(x[37] - x[36] == 0.2)
    m.Equation(x[38] - x[37] == 0.2)
    m.Equation(x[39] - x[38] == 0.2)
    m.Equation(x[40] - x[39] == 0.2)
    m.Equation(x[22] - x[21] - 0.2*x[51] == 0)
    m.Equation(x[23] - x[22] - 0.2*x[52] == 0)
    m.Equation(x[24] - x[23] - 0.2*x[53] == 0)
    m.Equation(x[25] - x[24] - 0.2*x[54] == 0)
    m.Equation(x[26] - x[25] - 0.2*x[55] == 0)
    m.Equation(x[27] - x[26] - 0.2*x[56] == 0)
    m.Equation(x[28] - x[27] - 0.2*x[57] == 0)
    m.Equation(x[29] - x[28] - 0.2*x[58] == 0)
    m.Equation(x[30] - x[29] - 0.2*x[59] == 0)
    m.Equation(x[10] - x[30] - 0.2*x[60] == 0)
    m.Equation(x[11] + x[51] == 2)
    m.Equation(x[12] + x[52] == 2)
    m.Equation(x[13] + x[53] == 2)
    m.Equation(x[14] + x[54] == 2)
    m.Equation(x[15] + x[55] == 2)
    m.Equation(x[16] + x[56] == 2)
    m.Equation(x[17] + x[57] == 2)
    m.Equation(x[18] + x[58] == 2)
    m.Equation(x[19] + x[59] == 2)
    m.Equation(x[20] + x[60] == 2)
    m.Minimize((x[10] - 1.66666666666667)**2 + 0.2*x[0]**2 + 0.2*x[1]**2 + 0.2*x[2]**2 + 0.2*x[3]**2 + 0.2*x[4]**2
        + 0.2*x[5]**2 + 0.2*x[6]**2 + 0.2*x[7]**2 + 0.2*x[8]**2 + 0.2*x[9]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
