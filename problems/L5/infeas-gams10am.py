"""infeas-gams10am

Set:          L5, Meszaros LP collection
Application:  infeasible or test LP written in GAMS
Type:         LP, minimize
Solver size:  161 variables (0 integer), 114 equations, 110 slacks
Model:        51 variables, 114 constraints (4 equalities), 298 linear or quadratic nonzeros
Features:     infeasible; fixed variables
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       meszaros-infeas__gams10am.mps
Also in:      M5/gams10am
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(4.181818182, lb=4.181818182, ub=10))
    x.append(m.Var(0.363636364, lb=0.363636364, ub=10))
    x.append(m.Var(0, lb=-3.454545455, ub=10))
    x.append(m.Var(0, lb=-7.272727273, ub=10))
    x += [m.Var(0, lb=-10, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=-7.272727273, ub=10))
    x.append(m.Var(0, lb=-3.454545455, ub=10))
    x.append(m.Var(0.363636364, lb=0.363636364, ub=10))
    x.append(m.Var(4.181818182, lb=4.181818182, ub=10))
    x.append(m.Var(0, lb=-3.818181818, ub=3.818181818))
    x.append(m.Var(0, lb=-7.636363636, ub=7.636363636))
    x += [m.Var(0, lb=-10, ub=10) for _ in range(6)]
    x.append(m.Var(0, lb=-7.636363636, ub=7.636363636))
    x += [m.Var(0, lb=-3.818181818, ub=3.818181818) for _ in range(2)]
    x.append(m.Var(0, lb=-7.636363636, ub=7.636363636))
    x += [m.Var(0, lb=-10, ub=10) for _ in range(6)]
    x.append(m.Var(0, lb=-7.636363636, ub=7.636363636))
    x.append(m.Var(0, lb=-3.818181818, ub=3.818181818))
    x.append(m.Param(7.272727273))
    x.append(m.Param(6.545454545))
    x.append(m.Param(5.818181818))
    x.append(m.Param(5.090909091))
    x.append(m.Param(4.363636364))
    x.append(m.Param(3.636363636))
    x.append(m.Param(2.909090909))
    x.append(m.Param(2.181818182))
    x.append(m.Param(1.454545455))
    x.append(m.Param(0.727272727))
    x.append(m.Var(0, lb=-0.727272727, ub=0.727272727))
    x.append(m.Var(0, lb=-1.454545455, ub=1.454545455))
    x.append(m.Var(0, lb=-2.181818182, ub=2.181818182))
    x.append(m.Var(0, lb=-2.629370629, ub=2.909090909))
    x.append(m.Var(0, lb=-1.902097902, ub=3.636363636))
    x.append(m.Var(0, lb=-1.174825175, ub=4.363636364))
    x.append(m.Var(0, lb=-0.447552448, ub=5.090909091))
    x.append(m.Var(0.27972028, lb=0.27972028, ub=4.643356643))
    x.append(m.Var(1.006993007, lb=1.006993007, ub=3.916083916))
    x.append(m.Var(1.734265734, lb=1.734265734, ub=3.188811189))
    x.append(m.Var(0, lb=-0.727272727, ub=0.727272727))
    x.append(m.Var(0, lb=-1.454545455, ub=1.454545455))
    x.append(m.Var(0, lb=-2.181818182, ub=2.181818182))
    x.append(m.Var(0, lb=-2.909090909, ub=2.909090909))
    x += [m.Var(0, lb=-3.636363636, ub=3.636363636) for _ in range(2)]
    x.append(m.Var(0, lb=-2.909090909, ub=2.909090909))
    x.append(m.Var(0, lb=-2.181818182, ub=2.181818182))
    x.append(m.Var(0, lb=-1.454545455, ub=1.454545455))
    x.append(m.Var(0, lb=-0.727272727, ub=0.727272727))
    x.append(m.Var(0))
    m.Equation(x[1] - x[0] <= 3.818181818)
    m.Equation(x[2] - x[1] <= 3.818181818)
    m.Equation(x[3] - x[2] <= 3.818181818)
    m.Equation(x[4] - x[3] <= 3.818181818)
    m.Equation(x[5] - x[4] <= 3.818181818)
    m.Equation(x[6] - x[5] <= 3.818181818)
    m.Equation(x[7] - x[6] <= 3.818181818)
    m.Equation(x[8] - x[7] <= 3.818181818)
    m.Equation(x[9] - x[8] <= 3.818181818)
    m.Equation(x[11] - x[10] <= 3.818181818)
    m.Equation(x[12] - x[11] <= 3.818181818)
    m.Equation(x[13] - x[12] <= 3.818181818)
    m.Equation(x[14] - x[13] <= 3.818181818)
    m.Equation(x[15] - x[14] <= 3.818181818)
    m.Equation(x[16] - x[15] <= 3.818181818)
    m.Equation(x[17] - x[16] <= 3.818181818)
    m.Equation(x[18] - x[17] <= 3.818181818)
    m.Equation(x[19] - x[18] <= 3.818181818)
    m.Equation(x[21] - x[20] <= 3.818181818)
    m.Equation(x[22] - x[21] <= 3.818181818)
    m.Equation(x[23] - x[22] <= 3.818181818)
    m.Equation(x[24] - x[23] <= 3.818181818)
    m.Equation(x[25] - x[24] <= 3.818181818)
    m.Equation(x[26] - x[25] <= 3.818181818)
    m.Equation(x[27] - x[26] <= 3.818181818)
    m.Equation(x[28] - x[27] <= 3.818181818)
    m.Equation(x[29] - x[28] <= 3.818181818)
    m.Equation(x[31] - x[30] <= 0.727272727)
    m.Equation(x[32] - x[31] <= 0.727272727)
    m.Equation(x[33] - x[32] <= 0.727272727)
    m.Equation(x[34] - x[33] <= 0.727272727)
    m.Equation(x[35] - x[34] <= 0.727272727)
    m.Equation(x[36] - x[35] <= 0.727272727)
    m.Equation(x[37] - x[36] <= 0.727272727)
    m.Equation(x[38] - x[37] <= 0.727272727)
    m.Equation(x[39] - x[38] <= 0.727272727)
    m.Equation(x[41] - x[40] <= 0.727272727)
    m.Equation(x[42] - x[41] <= 0.727272727)
    m.Equation(x[43] - x[42] <= 0.727272727)
    m.Equation(x[44] - x[43] <= 0.727272727)
    m.Equation(x[45] - x[44] <= 0.727272727)
    m.Equation(x[46] - x[45] <= 0.727272727)
    m.Equation(x[47] - x[46] <= 0.727272727)
    m.Equation(x[48] - x[47] <= 0.727272727)
    m.Equation(x[49] - x[48] <= 0.727272727)
    m.Equation(x[51] - x[50] <= 0.727272727)
    m.Equation(x[52] - x[51] <= 0.727272727)
    m.Equation(x[53] - x[52] <= 0.727272727)
    m.Equation(x[54] - x[53] <= 0.727272727)
    m.Equation(x[55] - x[54] <= 0.727272727)
    m.Equation(x[56] - x[55] <= 0.727272727)
    m.Equation(x[57] - x[56] <= 0.727272727)
    m.Equation(x[58] - x[57] <= 0.727272727)
    m.Equation(x[59] - x[58] <= 0.727272727)
    m.Equation(x[1] - x[0] >= -3.818181818)
    m.Equation(x[2] - x[1] >= -3.818181818)
    m.Equation(x[3] - x[2] >= -3.818181818)
    m.Equation(x[4] - x[3] >= -3.818181818)
    m.Equation(x[5] - x[4] >= -3.818181818)
    m.Equation(x[6] - x[5] >= -3.818181818)
    m.Equation(x[7] - x[6] >= -3.818181818)
    m.Equation(x[8] - x[7] >= -3.818181818)
    m.Equation(x[9] - x[8] >= -3.818181818)
    m.Equation(x[11] - x[10] >= -3.818181818)
    m.Equation(x[12] - x[11] >= -3.818181818)
    m.Equation(x[13] - x[12] >= -3.818181818)
    m.Equation(x[14] - x[13] >= -3.818181818)
    m.Equation(x[15] - x[14] >= -3.818181818)
    m.Equation(x[16] - x[15] >= -3.818181818)
    m.Equation(x[17] - x[16] >= -3.818181818)
    m.Equation(x[18] - x[17] >= -3.818181818)
    m.Equation(x[19] - x[18] >= -3.818181818)
    m.Equation(x[21] - x[20] >= -3.818181818)
    m.Equation(x[22] - x[21] >= -3.818181818)
    m.Equation(x[23] - x[22] >= -3.818181818)
    m.Equation(x[24] - x[23] >= -3.818181818)
    m.Equation(x[25] - x[24] >= -3.818181818)
    m.Equation(x[26] - x[25] >= -3.818181818)
    m.Equation(x[27] - x[26] >= -3.818181818)
    m.Equation(x[28] - x[27] >= -3.818181818)
    m.Equation(x[29] - x[28] >= -3.818181818)
    m.Equation(x[31] - x[30] >= -0.727272727)
    m.Equation(x[32] - x[31] >= -0.727272727)
    m.Equation(x[33] - x[32] >= -0.727272727)
    m.Equation(x[34] - x[33] >= -0.727272727)
    m.Equation(x[35] - x[34] >= -0.727272727)
    m.Equation(x[36] - x[35] >= -0.727272727)
    m.Equation(x[37] - x[36] >= -0.727272727)
    m.Equation(x[38] - x[37] >= -0.727272727)
    m.Equation(x[39] - x[38] >= -0.727272727)
    m.Equation(x[41] - x[40] >= -0.727272727)
    m.Equation(x[42] - x[41] >= -0.727272727)
    m.Equation(x[43] - x[42] >= -0.727272727)
    m.Equation(x[44] - x[43] >= -0.727272727)
    m.Equation(x[45] - x[44] >= -0.727272727)
    m.Equation(x[46] - x[45] >= -0.727272727)
    m.Equation(x[47] - x[46] >= -0.727272727)
    m.Equation(x[48] - x[47] >= -0.727272727)
    m.Equation(x[49] - x[48] >= -0.727272727)
    m.Equation(x[51] - x[50] >= -0.727272727)
    m.Equation(x[52] - x[51] >= -0.727272727)
    m.Equation(x[53] - x[52] >= -0.727272727)
    m.Equation(x[54] - x[53] >= -0.727272727)
    m.Equation(x[55] - x[54] >= -0.727272727)
    m.Equation(x[56] - x[55] >= -0.727272727)
    m.Equation(x[57] - x[56] >= -0.727272727)
    m.Equation(x[58] - x[57] >= -0.727272727)
    m.Equation(x[59] - x[58] >= -0.727272727)
    m.Equation(0.381818182*x[0] + 0.381818182*x[1] + 0.381818182*x[2] + 0.381818182*x[3] + 0.381818182*x[4]
        + 0.381818182*x[5] + 0.381818182*x[6] + 0.381818182*x[7] + 0.381818182*x[8] + 0.381818182*x[9]
        - 0.072727273*x[30] - 0.072727273*x[31] - 0.072727273*x[32] - 0.072727273*x[33]
        - 0.072727273*x[34] - 0.072727273*x[35] - 0.072727273*x[36] - 0.072727273*x[37]
        - 0.072727273*x[38] - 0.072727273*x[39] == -17.16363636)
    m.Equation(0.381818182*x[10] + 0.381818182*x[11] + 0.381818182*x[12] + 0.381818182*x[13] + 0.381818182*x[14]
        + 0.381818182*x[15] + 0.381818182*x[16] + 0.381818182*x[17] + 0.381818182*x[18]
        + 0.381818182*x[19] - 0.072727273*x[40] - 0.072727273*x[41] - 0.072727273*x[42]
        - 0.072727273*x[43] - 0.072727273*x[44] - 0.072727273*x[45] - 0.072727273*x[46]
        - 0.072727273*x[47] - 0.072727273*x[48] - 0.072727273*x[49] == 12.88951049)
    m.Equation(0.381818182*x[20] + 0.381818182*x[21] + 0.381818182*x[22] + 0.381818182*x[23] + 0.381818182*x[24]
        + 0.381818182*x[25] + 0.381818182*x[26] + 0.381818182*x[27] + 0.381818182*x[28]
        + 0.381818182*x[29] - 0.072727273*x[50] - 0.072727273*x[51] - 0.072727273*x[52]
        - 0.072727273*x[53] - 0.072727273*x[54] - 0.072727273*x[55] - 0.072727273*x[56]
        - 0.072727273*x[57] - 0.072727273*x[58] - 0.072727273*x[59] == 0)
    m.Equation(0.072727273*x[30] + 0.072727273*x[31] + 0.072727273*x[32] + 0.072727273*x[33] + 0.072727273*x[34]
        + 0.072727273*x[35] + 0.072727273*x[36] + 0.072727273*x[37] + 0.072727273*x[38]
        + 0.072727273*x[39] <= 14.10909091)
    m.Equation(0.072727273*x[30] + 0.072727273*x[31] + 0.072727273*x[32] + 0.072727273*x[33] + 0.072727273*x[34]
        + 0.072727273*x[35] + 0.072727273*x[36] + 0.072727273*x[37] + 0.072727273*x[38]
        + 0.072727273*x[39] >= -2.675524491)
    m.Equation(x[60] == 1)
    m.Minimize(x[60])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
