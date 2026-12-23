"""gridneti

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The nonlinear network problem by Toint and Tuyttens
Type:         NLP, minimize
Solver size:  61 variables (0 integer), 36 equations, 0 slacks
Model:        61 variables, 36 constraints (36 equalities), 120 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: sqrt
Reference:    40.2474646976, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       gridneti.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0, lb=0.1))
    x.append(m.Var(0, lb=0))
    m.Equation(x[0] + x[1] == 10)
    m.Equation(x[2] - x[0] + x[3] == 0)
    m.Equation(x[4] - x[2] + x[5] == 0)
    m.Equation(x[6] - x[4] + x[7] == 0)
    m.Equation(x[8] - x[6] + x[9] == 0)
    m.Equation(x[10] - x[8] == 0)
    m.Equation(x[11] - x[1] + x[12] == 0)
    m.Equation(x[13] - x[3] - x[11] + x[14] == 0)
    m.Equation(x[15] - x[5] - x[13] + x[16] == 0)
    m.Equation(x[17] - x[7] - x[15] + x[18] == 0)
    m.Equation(x[19] - x[9] - x[17] + x[20] == 0)
    m.Equation(x[21] - x[10] - x[19] == 0)
    m.Equation(x[22] - x[12] + x[23] == 0)
    m.Equation(x[24] - x[14] - x[22] + x[25] == 0)
    m.Equation(x[26] - x[16] - x[24] + x[27] == 0)
    m.Equation(x[28] - x[18] - x[26] + x[29] == 0)
    m.Equation(x[30] - x[20] - x[28] + x[31] == 0)
    m.Equation(x[32] - x[21] - x[30] == 0)
    m.Equation(x[33] - x[23] + x[34] == 0)
    m.Equation(x[35] - x[25] - x[33] + x[36] == 0)
    m.Equation(x[37] - x[27] - x[35] + x[38] == 0)
    m.Equation(x[39] - x[29] - x[37] + x[40] == 0)
    m.Equation(x[41] - x[31] - x[39] + x[42] == 0)
    m.Equation(x[43] - x[32] - x[41] == 0)
    m.Equation(x[44] - x[34] + x[45] == 0)
    m.Equation(x[46] - x[36] - x[44] + x[47] == 0)
    m.Equation(x[48] - x[38] - x[46] + x[49] == 0)
    m.Equation(x[50] - x[40] - x[48] + x[51] == 0)
    m.Equation(x[52] - x[42] - x[50] + x[53] == 0)
    m.Equation(x[54] - x[43] - x[52] == 0)
    m.Equation(x[55] - x[45] == 0)
    m.Equation(x[56] - x[47] - x[55] == 0)
    m.Equation(x[57] - x[49] - x[56] == 0)
    m.Equation(x[58] - x[51] - x[57] == 0)
    m.Equation(x[59] - x[53] - x[58] == 0)
    m.Equation(-x[54] - x[59] == -10)
    t0 = m.Intermediate(0.01*(x[0]*x[0]) + 0.01*(x[4]*x[4]) + 0.01*(x[8]*x[8]) + 0.01*(x[10]*x[10]) + 0.01*(x[1]*x[1])
        + 0.01*(x[32]*x[32]) + 0.01*(x[23]*x[23]) + 0.01*(x[54]*x[54]) + 0.01*(x[45]*x[45])
        + 0.01*(x[55]*x[55]) + 0.01*(x[57]*x[57]) + 0.01*(x[59]*x[59]) + 0.01*(x[3]*x[3])
        + 0.01*(x[5]*x[5]) + 0.01*(x[11]*x[11]) + 0.01*(x[22]*x[22]) + 0.01*(x[14]*x[14])
        + 0.01*(x[16]*x[16]) + 0.01*(x[13]*x[13]) + 0.01*(x[24]*x[24]) + 0.01*(x[25]*x[25])
        + 0.01*(x[27]*x[27]) + 0.01*(x[15]*x[15]) + 0.01*(x[26]*x[26]) + 0.01*(x[36]*x[36])
        + 0.01*(x[38]*x[38]) + 0.01*(x[17]*x[17]) + 0.01*(x[28]*x[28]) + 0.01*(x[47]*x[47])
        + 0.01*(x[49]*x[49]) + 0.01*(x[19]*x[19]) + 0.01*(x[30]*x[30]) + 0.01*(x[2]*x[2])
        + 0.01*(x[56]*x[56]) + 0.01*(x[12]*x[12]) + 0.01*(x[21]*x[21]) + 1.0000000000119083*(x[7]*x[7])
        + 1.0000000000119083*(x[9]*x[9]) + 1.0000000000119083*(x[33]*x[33])
        + 1.0000000000119083*(x[44]*x[44]) + 1.0000000000119083*(x[18]*x[18])
        + 1.0000000000119083*(x[20]*x[20]) + 1.0000000000119083*(x[35]*x[35])
        + 1.0000000000119083*(x[46]*x[46]) + 1.0000000000119083*(x[29]*x[29])
        + 1.0000000000119083*(x[31]*x[31]) + 1.0000000000119083*(x[37]*x[37])
        + 1.0000000000119083*(x[48]*x[48]) + 1.0000000000119083*(x[40]*x[40])
        + 1.0000000000119083*(x[42]*x[42]) + 1.0000000000119083*(x[39]*x[39])
        + 1.0000000000119083*(x[50]*x[50]) + 1.0000000000119083*(x[51]*x[51])
        + 1.0000000000119083*(x[53]*x[53]) + 1.0000000000119083*(x[41]*x[41])
        + 1.0000000000119083*(x[52]*x[52]) + 1.0000000000119083*(x[6]*x[6])
        + 1.0000000000119083*(x[58]*x[58]) + 1.0000000000119083*(x[34]*x[34])
        + 1.0000000000119083*(x[43]*x[43]) + 0.01*m.sqrt(2*(x[0]*(x[0] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[1]*(x[1] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[2]*(x[2] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[3]*(x[3] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[4]*(x[4] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[5]*(x[5] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[6]*(x[6] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[7]*(x[7] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[8]*(x[8] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[9]*(x[9] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[10]*(x[10] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[11]*(x[11] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[12]*(x[12] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[13]*(x[13] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[14]*(x[14] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[15]*(x[15] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[16]*(x[16] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[17]*(x[17] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[18]*(x[18] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[19]*(x[19] - x[60])) + x[60]*x[60] + 1))
    t1 = m.Intermediate(0.01*m.sqrt(2*(x[20]*(x[20] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[21]*(x[21] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[22]*(x[22] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[23]*(x[23] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[24]*(x[24] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[25]*(x[25] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[26]*(x[26] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[27]*(x[27] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[28]*(x[28] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[29]*(x[29] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[30]*(x[30] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[31]*(x[31] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[32]*(x[32] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[33]*(x[33] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[34]*(x[34] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[35]*(x[35] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[36]*(x[36] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[37]*(x[37] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[38]*(x[38] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[39]*(x[39] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[40]*(x[40] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[41]*(x[41] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[42]*(x[42] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[43]*(x[43] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[44]*(x[44] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[45]*(x[45] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[46]*(x[46] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[47]*(x[47] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[48]*(x[48] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[49]*(x[49] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[50]*(x[50] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[51]*(x[51] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[52]*(x[52] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[53]*(x[53] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[54]*(x[54] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[55]*(x[55] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[56]*(x[56] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[57]*(x[57] - x[60])) + x[60]*x[60] + 1)
        + 0.01*m.sqrt(2*(x[58]*(x[58] - x[60])) + x[60]*x[60] + 1)
        + 8.333332999999999e-06*(x[59] - x[58] + 10)**4)
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
