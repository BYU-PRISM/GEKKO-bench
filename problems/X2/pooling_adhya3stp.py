"""pooling_adhya3stp

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         NLP, minimize
Solver size:  111 variables (0 integer), 109 equations, 39 slacks
Model:        72 variables, 109 constraints (70 equalities), 389 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -561.0446875, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       pooling_adhya3stp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=75) for _ in range(8)]
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0, ub=1) for _ in range(20)]
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=10) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=10))
    m.Equation(x[40] - x[20]*x[8] == 0)
    m.Equation(x[41] - x[20]*x[9] == 0)
    m.Equation(x[42] - x[20]*x[10] == 0)
    m.Equation(x[43] - x[20]*x[11] == 0)
    m.Equation(x[44] - x[21]*x[8] == 0)
    m.Equation(x[45] - x[21]*x[9] == 0)
    m.Equation(x[46] - x[21]*x[10] == 0)
    m.Equation(x[47] - x[21]*x[11] == 0)
    m.Equation(x[48] - x[22]*x[12] == 0)
    m.Equation(x[49] - x[22]*x[13] == 0)
    m.Equation(x[50] - x[22]*x[14] == 0)
    m.Equation(x[51] - x[22]*x[15] == 0)
    m.Equation(x[52] - x[23]*x[12] == 0)
    m.Equation(x[53] - x[23]*x[13] == 0)
    m.Equation(x[54] - x[23]*x[14] == 0)
    m.Equation(x[55] - x[23]*x[15] == 0)
    m.Equation(x[56] - x[24]*x[12] == 0)
    m.Equation(x[57] - x[24]*x[13] == 0)
    m.Equation(x[58] - x[24]*x[14] == 0)
    m.Equation(x[59] - x[24]*x[15] == 0)
    m.Equation(x[60] - x[25]*x[16] == 0)
    m.Equation(x[61] - x[25]*x[17] == 0)
    m.Equation(x[62] - x[25]*x[18] == 0)
    m.Equation(x[63] - x[25]*x[19] == 0)
    m.Equation(x[64] - x[26]*x[16] == 0)
    m.Equation(x[65] - x[26]*x[17] == 0)
    m.Equation(x[66] - x[26]*x[18] == 0)
    m.Equation(x[67] - x[26]*x[19] == 0)
    m.Equation(x[68] - x[27]*x[16] == 0)
    m.Equation(x[69] - x[27]*x[17] == 0)
    m.Equation(x[70] - x[27]*x[18] == 0)
    m.Equation(x[71] - x[27]*x[19] == 0)
    m.Equation(x[40] - x[28]*x[0] == 0)
    m.Equation(x[41] - x[29]*x[0] == 0)
    m.Equation(x[42] - x[30]*x[0] == 0)
    m.Equation(x[43] - x[31]*x[0] == 0)
    m.Equation(x[44] - x[28]*x[1] == 0)
    m.Equation(x[45] - x[29]*x[1] == 0)
    m.Equation(x[46] - x[30]*x[1] == 0)
    m.Equation(x[47] - x[31]*x[1] == 0)
    m.Equation(x[48] - x[32]*x[2] == 0)
    m.Equation(x[49] - x[33]*x[2] == 0)
    m.Equation(x[50] - x[34]*x[2] == 0)
    m.Equation(x[51] - x[35]*x[2] == 0)
    m.Equation(x[52] - x[32]*x[3] == 0)
    m.Equation(x[53] - x[33]*x[3] == 0)
    m.Equation(x[54] - x[34]*x[3] == 0)
    m.Equation(x[55] - x[35]*x[3] == 0)
    m.Equation(x[56] - x[32]*x[4] == 0)
    m.Equation(x[57] - x[33]*x[4] == 0)
    m.Equation(x[58] - x[34]*x[4] == 0)
    m.Equation(x[59] - x[35]*x[4] == 0)
    m.Equation(x[60] - x[36]*x[5] == 0)
    m.Equation(x[61] - x[37]*x[5] == 0)
    m.Equation(x[62] - x[38]*x[5] == 0)
    m.Equation(x[63] - x[39]*x[5] == 0)
    m.Equation(x[64] - x[36]*x[6] == 0)
    m.Equation(x[65] - x[37]*x[6] == 0)
    m.Equation(x[66] - x[38]*x[6] == 0)
    m.Equation(x[67] - x[39]*x[6] == 0)
    m.Equation(x[68] - x[36]*x[7] == 0)
    m.Equation(x[69] - x[37]*x[7] == 0)
    m.Equation(x[70] - x[38]*x[7] == 0)
    m.Equation(x[71] - x[39]*x[7] == 0)
    m.Equation(x[40] + x[41] + x[42] + x[43] <= 75)
    m.Equation(x[44] + x[45] + x[46] + x[47] <= 75)
    m.Equation(x[48] + x[49] + x[50] + x[51] <= 75)
    m.Equation(x[52] + x[53] + x[54] + x[55] <= 75)
    m.Equation(x[56] + x[57] + x[58] + x[59] <= 75)
    m.Equation(x[60] + x[61] + x[62] + x[63] <= 75)
    m.Equation(x[64] + x[65] + x[66] + x[67] <= 75)
    m.Equation(x[68] + x[69] + x[70] + x[71] <= 75)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] <= 75)
    m.Equation(x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] <= 75)
    m.Equation(x[60] + x[61] + x[62] + x[63] + x[64] + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] <= 75)
    m.Equation(x[40] + x[44] + x[48] + x[52] + x[56] + x[60] + x[64] + x[68] <= 10)
    m.Equation(x[41] + x[45] + x[49] + x[53] + x[57] + x[61] + x[65] + x[69] <= 25)
    m.Equation(x[42] + x[46] + x[50] + x[54] + x[58] + x[62] + x[66] + x[70] <= 30)
    m.Equation(x[43] + x[47] + x[51] + x[55] + x[59] + x[63] + x[67] + x[71] <= 10)
    m.Equation(x[44] - 2*x[40] + x[48] - 2*x[56] - 1.2*x[60] + 2*x[64] <= 0)
    m.Equation(3*x[40] - 2*x[44] + 2.5*x[48] - 0.3*x[56] - 0.3*x[60] - 2*x[64] <= 0)
    m.Equation(0.75*x[40] - 0.25*x[44] - 0.25*x[48] - 0.25*x[52] + 0.75*x[56] + 0.75*x[60] - 1.55*x[64] - 0.25*x[68] <= 0)
    m.Equation(1.25*x[44] - 0.25*x[40] + 0.15*x[48] + 0.25*x[52] + 0.85*x[56] + 2.75*x[60] + 2.15*x[64] + 0.25*x[68] <= 0)
    m.Equation(x[48] - x[40] - 2*x[44] - 3*x[52] - 3*x[56] + 0.0999999999999996*x[60] - 2.5*x[64] - x[68] <= 0)
    m.Equation(4*x[40] - x[44] + 5*x[48] - x[52] + 2*x[56] - 2*x[60] - 2.1*x[64] - 3*x[68] <= 0)
    m.Equation(x[65] - 3*x[41] - x[53] - 3*x[57] - 2.2*x[61] - x[69] <= 0)
    m.Equation(3.5*x[41] - 1.5*x[45] + 3*x[49] + 0.5*x[53] + 0.2*x[57] + 0.2*x[61] - 1.5*x[65] + 0.5*x[69] <= 0)
    m.Equation(0.5*x[41] - 0.5*x[45] - 0.5*x[49] - 0.5*x[53] + 0.5*x[57] + 0.5*x[61] - 1.8*x[65] - 0.5*x[69] <= 0)
    m.Equation(0.5*x[45] - x[41] - 0.6*x[49] - 0.5*x[53] + 0.1*x[57] + 2*x[61] + 1.4*x[65] - 0.5*x[69] <= 0)
    m.Equation(-(2*x[41]) - 3*x[45] - 4*x[53] - 4*x[57] - 0.9*x[61] - 3.5*x[65] - 2*x[69] <= 0)
    m.Equation(3*x[41] - 2*x[45] + 4*x[49] - 2*x[53] + x[57] - 3*x[61] - 3.1*x[65] - 4*x[69] <= 0)
    m.Equation(2.5*x[46] - 0.5*x[42] + 2.5*x[50] + 1.5*x[54] - 0.5*x[58] + 0.3*x[62] + 3.5*x[66] + 1.5*x[70] <= 0)
    m.Equation(0.5*x[42] - 4.5*x[46] - 2.5*x[54] - 2.8*x[58] - 2.8*x[62] - 4.5*x[66] - 2.5*x[70] <= 0)
    m.Equation(0.1*x[42] - 0.9*x[46] - 0.9*x[50] - 0.9*x[54] + 0.1*x[58] + 0.1*x[62] - 2.2*x[66] - 0.9*x[70] <= 0)
    m.Equation(1.2*x[46] - 0.3*x[42] + 0.1*x[50] + 0.2*x[54] + 0.8*x[58] + 2.7*x[62] + 2.1*x[66] + 0.2*x[70] <= 0)
    m.Equation(-(2*x[42]) - 3*x[46] - 4*x[54] - 4*x[58] - 0.9*x[62] - 3.5*x[66] - 2*x[70] <= 0)
    m.Equation(3*x[42] - 2*x[46] + 4*x[50] - 2*x[54] + x[58] - 3*x[62] - 3.1*x[66] - 4*x[70] <= 0)
    m.Equation(x[47] - 2*x[43] + x[51] - 2*x[59] - 1.2*x[63] + 2*x[67] <= 0)
    m.Equation(2*x[43] - 3*x[47] + 1.5*x[51] - x[55] - 1.3*x[59] - 1.3*x[63] - 3*x[67] - x[71] <= 0)
    m.Equation(-x[47] - x[51] - x[55] - 2.3*x[67] - x[71] <= 0)
    m.Equation(0.2*x[47] - 1.3*x[43] - 0.9*x[51] - 0.8*x[55] - 0.2*x[59] + 1.7*x[63] + 1.1*x[67] - 0.8*x[71] <= 0)
    m.Equation(x[51] - x[43] - 2*x[47] - 3*x[55] - 3*x[59] + 0.0999999999999996*x[63] - 2.5*x[67] - x[71] <= 0)
    m.Equation(3*x[43] - 2*x[47] + 4*x[51] - 2*x[55] + x[59] - 3*x[63] - 3.1*x[67] - 4*x[71] <= 0)
    m.Equation(x[20] + x[21] == 1)
    m.Equation(x[22] + x[23] + x[24] == 1)
    m.Equation(x[25] + x[26] + x[27] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] == 1)
    m.Minimize(x[71] - 9*x[40] - 18*x[41] - 8*x[42] - 3*x[43] - 13*x[44] - 22*x[45] - 12*x[46] - 7*x[47] - 14*x[48]
        - 23*x[49] - 13*x[50] - 8*x[51] - 6*x[52] - 15*x[53] - 5*x[54] - 11*x[56] - 20*x[57] - 10*x[58]
        - 5*x[59] - 11*x[60] - 20*x[61] - 10*x[62] - 5*x[63] - 7*x[64] - 16*x[65] - 6*x[66] - x[67]
        - 5*x[68] - 14*x[69] - 4*x[70])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
