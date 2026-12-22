"""kall_ellipsoids_tc02b

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  143 variables (0 integer), 128 equations, 19 slacks
Model:        124 variables, 128 constraints (109 equalities), 250 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: sqrt
Reference:    32.4, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_ellipsoids_tc02b.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(21)]
    x += [m.Var(0, lb=-1.69454444444444, ub=1.69454444444444) for _ in range(3)]
    x.append(m.Var(0, lb=-1.69444444444444, ub=1.69444444444444))
    x += [m.Var(0, lb=-1.69454444444444, ub=1.69454444444444) for _ in range(2)]
    x += [m.Var(0, lb=-1.69444444444444, ub=1.69444444444444) for _ in range(2)]
    x.append(m.Var(0, lb=-1.69454444444444, ub=1.69454444444444))
    x += [m.Var(0, lb=-3.48536077097506, ub=3.48536077097506) for _ in range(3)]
    x.append(m.Var(0, lb=-3.48526077097506, ub=3.48526077097506))
    x += [m.Var(0, lb=-3.48536077097506, ub=3.48536077097506) for _ in range(2)]
    x += [m.Var(0, lb=-3.48526077097506, ub=3.48526077097506) for _ in range(2)]
    x.append(m.Var(0, lb=-3.48536077097506, ub=3.48536077097506))
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x += [m.Var(1, lb=-1, ub=1) for _ in range(2)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x.append(m.Var(1, lb=-1, ub=1))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(3)]
    x += [m.Var(0.333333333333333, lb=0.333333333333333, ub=0.666666666666667) for _ in range(3)]
    x += [m.Var(0.666666666666667, lb=0.666666666666667, ub=1.42857142857143) for _ in range(3)]
    x.append(m.Var(4.5, lb=4.5, ub=7))
    x.append(m.Var(2.5, lb=2.5, ub=4))
    x.append(m.Var(2, lb=2, ub=4))
    x += [m.Var(0, lb=-1, ub=1) for _ in range(36)]
    x.append(m.Var(16.9646003293849, lb=16.9646003293849))
    x.append(m.Var(1, lb=1, ub=6))
    x += [m.Var(1, lb=1, ub=3) for _ in range(2)]
    x.append(m.Var(0.7, lb=0.7, ub=6.3))
    x += [m.Var(0.7, lb=0.7, ub=3.3) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=4) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=4) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=4) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=4) for _ in range(2)]
    m.Equation(x[105] - x[66]*x[67]*x[68] == 0)
    m.Equation(x[39]*x[43]*x[47] - x[39]*x[44]*x[46] - x[40]*x[42]*x[47] + x[40]*x[45]*x[44] + x[42]*x[41]*x[46]
        - x[41]*x[43]*x[45] == 1)
    m.Equation(x[48]*x[52]*x[56] - x[48]*x[53]*x[55] - x[49]*x[51]*x[56] + x[49]*x[54]*x[53] + x[51]*x[50]*x[55]
        - x[50]*x[52]*x[54] == 1)
    m.Equation(x[60]**2 - x[25]*x[29] + x[26]*x[28] == 0)
    m.Equation(x[63]**2 - x[34]*x[38] + x[35]*x[37] == 0)
    m.Equation(x[61]**2 - x[21]*x[29] + x[23]*x[27] == 0)
    m.Equation(x[64]**2 - x[30]*x[38] + x[32]*x[36] == 0)
    m.Equation(x[62]**2 - x[21]*x[25] + x[22]*x[24] == 0)
    m.Equation(x[65]**2 - x[30]*x[34] + x[31]*x[33] == 0)
    m.Equation(x[57]**2 + x[58]**2 + x[59]**2 == 1)
    m.Equation(x[69] - x[39]*x[39] == 0)
    m.Equation(x[70] - x[40]*x[40] == 0)
    m.Equation(x[71] - x[41]*x[41] == 0)
    m.Equation(x[72] - x[39]*x[42] == 0)
    m.Equation(x[73] - x[40]*x[43] == 0)
    m.Equation(x[74] - x[41]*x[44] == 0)
    m.Equation(x[75] - x[39]*x[45] == 0)
    m.Equation(x[76] - x[40]*x[46] == 0)
    m.Equation(x[77] - x[41]*x[47] == 0)
    m.Equation(x[78] - x[42]*x[42] == 0)
    m.Equation(x[79] - x[43]*x[43] == 0)
    m.Equation(x[80] - x[44]*x[44] == 0)
    m.Equation(x[81] - x[42]*x[45] == 0)
    m.Equation(x[82] - x[43]*x[46] == 0)
    m.Equation(x[83] - x[44]*x[47] == 0)
    m.Equation(x[84] - x[45]*x[45] == 0)
    m.Equation(x[85] - x[46]*x[46] == 0)
    m.Equation(x[86] - x[47]*x[47] == 0)
    m.Equation(x[87] - x[48]*x[48] == 0)
    m.Equation(x[88] - x[49]*x[49] == 0)
    m.Equation(x[89] - x[50]*x[50] == 0)
    m.Equation(x[90] - x[48]*x[51] == 0)
    m.Equation(x[91] - x[49]*x[52] == 0)
    m.Equation(x[92] - x[50]*x[53] == 0)
    m.Equation(x[93] - x[48]*x[54] == 0)
    m.Equation(x[94] - x[49]*x[55] == 0)
    m.Equation(x[95] - x[50]*x[56] == 0)
    m.Equation(x[96] - x[51]*x[51] == 0)
    m.Equation(x[97] - x[52]*x[52] == 0)
    m.Equation(x[98] - x[53]*x[53] == 0)
    m.Equation(x[99] - x[51]*x[54] == 0)
    m.Equation(x[100] - x[52]*x[55] == 0)
    m.Equation(x[101] - x[53]*x[56] == 0)
    m.Equation(x[102] - x[54]*x[54] == 0)
    m.Equation(x[103] - x[55]*x[55] == 0)
    m.Equation(x[104] - x[56]*x[56] == 0)
    m.Equation(x[68]**3 - x[105] <= 0)
    m.Equation(x[57]*x[18] + x[58]*x[19] + x[59]*x[20]
        - m.sqrt((x[0]*x[57])**2 + (x[3]*x[58])**2 + (x[6]*x[59])**2 + (x[1]*x[57])**2 + (x[4]*x[58])**2
        + (x[7]*x[59])**2 + (x[2]*x[57])**2 + (x[5]*x[58])**2 + (x[8]*x[59])**2)
        - m.sqrt((x[9]*x[57])**2 + (x[12]*x[58])**2 + (x[15]*x[59])**2 + (x[10]*x[57])**2 + (x[13]*x[58])**2
        + (x[16]*x[59])**2 + (x[11]*x[57])**2 + (x[14]*x[58])**2 + (x[17]*x[59])**2) >= 0)
    m.Equation(x[69] + x[70] + x[71] == 1)
    m.Equation(x[72] + x[73] + x[74] == 0)
    m.Equation(x[75] + x[76] + x[77] == 0)
    m.Equation(x[78] + x[79] + x[80] == 1)
    m.Equation(x[81] + x[82] + x[83] == 0)
    m.Equation(x[84] + x[85] + x[86] == 1)
    m.Equation(x[87] + x[88] + x[89] == 1)
    m.Equation(x[90] + x[91] + x[92] == 0)
    m.Equation(x[93] + x[94] + x[95] == 0)
    m.Equation(x[96] + x[97] + x[98] == 1)
    m.Equation(x[99] + x[100] + x[101] == 0)
    m.Equation(x[102] + x[103] + x[104] == 1)
    m.Equation(x[21] - 0.25*x[69] - 0.444444444444444*x[70] - x[71] == 0)
    m.Equation(x[22] - 0.25*x[72] - 0.444444444444444*x[73] - x[74] == 0)
    m.Equation(x[23] - 0.25*x[75] - 0.444444444444444*x[76] - x[77] == 0)
    m.Equation(x[25] - 0.25*x[78] - 0.444444444444444*x[79] - x[80] == 0)
    m.Equation(x[26] - 0.25*x[81] - 0.444444444444444*x[82] - x[83] == 0)
    m.Equation(x[29] - 0.25*x[84] - 0.444444444444444*x[85] - x[86] == 0)
    m.Equation(x[30] - 0.444444444444444*x[87] - x[88] - 2.04081632653061*x[89] == 0)
    m.Equation(x[31] - 0.444444444444444*x[90] - x[91] - 2.04081632653061*x[92] == 0)
    m.Equation(x[32] - 0.444444444444444*x[93] - x[94] - 2.04081632653061*x[95] == 0)
    m.Equation(x[34] - 0.444444444444444*x[96] - x[97] - 2.04081632653061*x[98] == 0)
    m.Equation(x[35] - 0.444444444444444*x[99] - x[100] - 2.04081632653061*x[101] == 0)
    m.Equation(x[38] - 0.444444444444444*x[102] - x[103] - 2.04081632653061*x[104] == 0)
    m.Equation(x[24] - x[22] == 0)
    m.Equation(x[27] - x[23] == 0)
    m.Equation(x[28] - x[26] == 0)
    m.Equation(x[33] - x[31] == 0)
    m.Equation(x[36] - x[32] == 0)
    m.Equation(x[37] - x[35] == 0)
    m.Equation(x[106] - x[66] <= -1)
    m.Equation(x[107] - x[67] <= -1)
    m.Equation(x[108] - x[68] <= -1)
    m.Equation(x[109] - x[66] <= -0.7)
    m.Equation(x[110] - x[67] <= -0.7)
    m.Equation(x[111] - x[68] <= -0.7)
    m.Equation(3*x[60] - x[106] + x[112] == 0)
    m.Equation(3*x[61] - x[107] + x[113] == 0)
    m.Equation(3*x[62] - x[108] + x[114] == 0)
    m.Equation(1.05*x[63] - x[109] + x[115] == 0)
    m.Equation(1.05*x[64] - x[110] + x[116] == 0)
    m.Equation(1.05*x[65] - x[111] + x[117] == 0)
    m.Equation(x[118] - 3*x[60] - x[106] == 0)
    m.Equation(x[119] - 3*x[61] - x[107] == 0)
    m.Equation(x[120] - 3*x[62] - x[108] == 0)
    m.Equation(x[121] - 1.05*x[63] - x[109] == 0)
    m.Equation(x[122] - 1.05*x[64] - x[110] == 0)
    m.Equation(x[123] - 1.05*x[65] - x[111] == 0)
    m.Equation(x[118] - x[66] <= 0)
    m.Equation(x[119] - x[67] <= 0)
    m.Equation(x[120] - x[68] <= 0)
    m.Equation(x[121] - x[66] <= 0)
    m.Equation(x[122] - x[67] <= 0)
    m.Equation(x[123] - x[68] <= 0)
    m.Equation(x[66] - x[67] >= 0)
    m.Equation(x[67] - x[68] >= 0)
    m.Equation(x[106] - 0.5*x[66] <= 0)
    m.Equation(x[107] - 0.5*x[67] <= 0)
    m.Equation(x[108] - 0.5*x[68] <= 0)
    m.Equation(x[18] - x[106] + x[109] == 0)
    m.Equation(x[19] - x[107] + x[110] == 0)
    m.Equation(x[20] - x[108] + x[111] == 0)
    m.Equation(x[0] - 2*x[39] == 0)
    m.Equation(x[1] - 1.5*x[40] == 0)
    m.Equation(x[2] - x[41] == 0)
    m.Equation(x[3] - 2*x[42] == 0)
    m.Equation(x[4] - 1.5*x[43] == 0)
    m.Equation(x[5] - x[44] == 0)
    m.Equation(x[6] - 2*x[45] == 0)
    m.Equation(x[7] - 1.5*x[46] == 0)
    m.Equation(x[8] - x[47] == 0)
    m.Equation(x[9] - 1.5*x[48] == 0)
    m.Equation(x[10] - x[49] == 0)
    m.Equation(x[11] - 0.7*x[50] == 0)
    m.Equation(x[12] - 1.5*x[51] == 0)
    m.Equation(x[13] - x[52] == 0)
    m.Equation(x[14] - 0.7*x[53] == 0)
    m.Equation(x[15] - 1.5*x[54] == 0)
    m.Equation(x[16] - x[55] == 0)
    m.Equation(x[17] - 0.7*x[56] == 0)
    m.Minimize(x[105])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
