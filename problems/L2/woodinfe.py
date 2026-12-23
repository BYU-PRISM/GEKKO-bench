"""woodinfe

Set:          L2, Netlib infeasible LP
Application:  infeasible LP collected by J. Chinneck
Type:         LP, minimize
Solver size:  89 variables (0 integer), 35 equations, 0 slacks
Model:        89 variables, 35 constraints (35 equalities), 209 linear or quadratic nonzeros
Features:     infeasible; equality constraints only
Reference:    infeasible (Netlib infeasible LP collection)
Checked:      model equals the source; infeasible, as the source
Source:       woodinfe.mps
Also in:      L5/infeas-woodinfe, M5/woodinfe
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=90))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=40))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=5))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0))
    x += [m.Var(100, lb=100) for _ in range(2)]
    x.append(m.Var(90, lb=90))
    x.append(m.Var(50, lb=50))
    x.append(m.Var(10, lb=10))
    x.append(m.Var(20, lb=20))
    x.append(m.Var(25, lb=25))
    x.append(m.Var(10, lb=10))
    x.append(m.Var(15, lb=15))
    x.append(m.Var(5, lb=5))
    x.append(m.Var(50, lb=50))
    x.append(m.Var(40, lb=40))
    x.append(m.Var(20, lb=20))
    x.append(m.Var(5, lb=5))
    x.append(m.Var(15, lb=15))
    x.append(m.Var(20, lb=20))
    x.append(m.Var(25, lb=25))
    x.append(m.Var(30, lb=30))
    x.append(m.Var(20, lb=20))
    x.append(m.Var(10, lb=10))
    x += [m.Var(0, lb=0) for _ in range(51)]
    m.Equation(x[0] + x[5] - x[38] - x[40] - x[42] - x[44] == 0)
    m.Equation(x[46] - x[18] + x[55] + x[67] + x[73] == 0)
    m.Equation(x[1] + x[6] - x[46] - x[49] - x[52] == 0)
    m.Equation(x[38] - x[19] + x[59] + x[69] + x[77] == 0)
    m.Equation(x[2] + x[7] - x[55] - x[59] - x[63] == 0)
    m.Equation(x[40] - x[20] + x[49] + x[71] + x[81] == 0)
    m.Equation(x[3] - x[67] - x[69] - x[71] == 0)
    m.Equation(x[42] - x[21] + x[52] + x[63] + x[85] == 0)
    m.Equation(x[4] - x[73] - x[77] - x[81] - x[85] == 0)
    m.Equation(x[44] - x[22] == 0)
    m.Equation(x[47] - x[23] + x[56] + x[74] == 0)
    m.Equation(x[8] - x[47] - x[50] - x[53] == 0)
    m.Equation(x[60] - x[24] + x[78] == 0)
    m.Equation(x[9] - x[56] - x[60] - x[64] == 0)
    m.Equation(x[50] - x[25] + x[82] == 0)
    m.Equation(x[53] - x[26] + x[64] + x[86] == 0)
    m.Equation(x[10] - x[74] - x[78] - x[82] - x[86] == 0)
    m.Equation(-x[27] == 0)
    m.Equation(x[11] - x[39] - x[41] - x[43] - x[45] == 0)
    m.Equation(x[48] - x[28] + x[57] + x[68] + x[75] == 0)
    m.Equation(x[12] - x[48] - x[51] - x[54] == 0)
    m.Equation(x[39] - x[29] + x[61] + x[70] + x[79] == 0)
    m.Equation(x[13] - x[57] - x[61] - x[65] == 0)
    m.Equation(x[41] - x[30] + x[51] + x[72] + x[83] == 0)
    m.Equation(x[14] - x[68] - x[70] - x[72] == 0)
    m.Equation(x[43] - x[31] + x[54] + x[65] + x[87] == 0)
    m.Equation(x[15] - x[75] - x[79] - x[83] - x[87] == 0)
    m.Equation(x[45] - x[32] == 0)
    m.Equation(x[58] - x[33] + x[76] == 0)
    m.Equation(x[62] - x[34] + x[80] == 0)
    m.Equation(x[16] - x[58] - x[62] - x[66] == 0)
    m.Equation(x[84] - x[35] == 0)
    m.Equation(x[66] - x[36] + x[88] == 0)
    m.Equation(x[17] - x[76] - x[80] - x[84] - x[88] == 0)
    m.Equation(-x[37] == 0)
    m.Minimize(10*x[0] + 11*x[1] + 12*x[2] + 15*x[3] + 11*x[4] + 12*x[5] + 15*x[6] + 12*x[7] + 50*x[8] + 50*x[9]
        + 60*x[10] + 30*x[11] + 35*x[12] + 40*x[13] + 40*x[14] + 50*x[15] + 45*x[16] + 55*x[17] + 10*x[38]
        + 10*x[39] + 12*x[40] + 12*x[41] + 12*x[42] + 12*x[43] + 15*x[44] + 15*x[45] + 11*x[46] + 11*x[47]
        + 11*x[48] + 15*x[49] + 15*x[50] + 15*x[51] + 18*x[52] + 18*x[53] + 18*x[54] + 12*x[55] + 12*x[56]
        + 12*x[57] + 12*x[58] + 15*x[59] + 15*x[60] + 15*x[61] + 15*x[62] + 5*x[63] + 5*x[64] + 5*x[65]
        + 5*x[66] + 14*x[67] + 14*x[68] + 16*x[69] + 16*x[70] + 5*x[71] + 5*x[72] + 20*x[73] + 20*x[74]
        + 20*x[75] + 20*x[76] + 18*x[77] + 18*x[78] + 18*x[79] + 18*x[80] + 10*x[81] + 10*x[82] + 10*x[83]
        + 10*x[84] + 15*x[85] + 15*x[86] + 15*x[87] + 15*x[88])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
