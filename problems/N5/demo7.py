"""demo7

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  agriculture
Type:         NLP, minimize
Solver size:  98 variables (0 integer), 57 equations, 28 slacks
Model:        70 variables, 57 constraints (29 equalities), 294 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1589042.38636, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       demo7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(13)]
    x += [m.Var(0) for _ in range(7)]
    x += [m.Var(0, lb=0, ub=25000) for _ in range(12)]
    x += [m.Var(0, lb=0) for _ in range(23)]
    x.append(m.Var(100))
    x.append(m.Var(200))
    x.append(m.Var(125))
    x.append(m.Var(350))
    x.append(m.Var(70))
    x.append(m.Var(120))
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0) for _ in range(3)]
    m.Equation(x[14] - 225*x[0] - 700*x[1] - 250*x[2] - 700*x[3] - 210*x[4] - 220*x[5] - 40*x[61] - 300*x[62]
        - 60*x[63] + 0.0462962962962963*x[0]**2 + 0.555555555555555*x[1]**2 + 0.178571428571429*x[2]**2
        + 0.166666666666667*x[3]**2 + 0.0368421052631579*x[4]**2 + 0.2*x[5]**2 == 0)
    m.Equation(x[6] + x[7] + x[8] + x[9] <= 4000)
    m.Equation(x[6] + x[7] + x[8] + x[9] <= 4000)
    m.Equation(x[6] + 0.5*x[7] + x[8] + x[9] + 0.5*x[10] <= 4000)
    m.Equation(x[6] + x[8] + x[9] + x[10] <= 4000)
    m.Equation(x[6] + 0.25*x[9] + x[10] + 0.25*x[11] <= 4000)
    m.Equation(x[10] + x[11] <= 4000)
    m.Equation(x[10] + x[11] + 0.75*x[12] <= 4000)
    m.Equation(x[10] + x[11] + x[12] <= 4000)
    m.Equation(x[10] + x[11] + x[12] <= 4000)
    m.Equation(x[10] + 0.5*x[11] + x[12] <= 4000)
    m.Equation(0.5*x[6] + 0.25*x[7] + 0.25*x[8] + 0.5*x[9] + 0.75*x[10] + 0.75*x[12] <= 4000)
    m.Equation(x[6] + x[7] + x[8] + x[9] <= 4000)
    m.Equation(1.72*x[6] + 4.5*x[7] + 0.75*x[8] + 5.16*x[9] - x[20] - x[32] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(0.5*x[6] + x[7] + 0.75*x[8] + 5*x[9] - x[21] - x[33] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(x[6] + 8*x[7] + 0.75*x[8] + 5*x[9] + 5*x[10] - x[22] - x[34] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(x[6] + 16*x[8] + 19.58*x[9] + 5*x[10] - x[23] - x[35] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(17.16*x[6] + 2.42*x[9] + 9*x[10] + 4.3*x[11] - x[24] - x[36] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(2.34*x[6] + 2*x[10] + 5.04*x[11] - x[25] - x[37] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(1.5*x[10] + 7.16*x[11] + 17*x[12] - x[26] - x[38] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(2*x[10] + 7.97*x[11] + 15*x[12] - x[27] - x[39] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(x[10] + 4.41*x[11] + 12*x[12] - x[28] - x[40] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(26*x[10] + 1.12*x[11] + 7*x[12] - x[29] - x[41] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(2.43*x[6] + 2.5*x[7] + 7.5*x[8] + 11.16*x[9] + 12*x[10] + 6*x[12] - x[30] - x[42] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(1.35*x[6] + 7.5*x[7] + 0.75*x[8] + 4.68*x[9] - x[31] - x[43] + 2*x[44] + 2*x[45] <= 0)
    m.Equation(x[10] + x[11] + x[12] - 2*x[44] - 2*x[45] - x[53] <= 0)
    m.Equation(x[6] + x[7] + x[8] + x[9] - 2*x[44] - 2*x[45] - x[54] <= 0)
    m.Equation(x[18] - 3*x[20] - 3*x[21] - 3*x[22] - 3*x[23] - 3*x[24] - 3*x[25] - 3*x[26] - 3*x[27] - 3*x[28]
        - 3*x[29] - 3*x[30] - 3*x[31] == 0)
    m.Equation(x[17] - 4*x[32] - 4*x[33] - 4*x[34] - 4*x[35] - 4*x[36] - 4*x[37] - 4*x[38] - 4*x[39] - 4*x[40]
        - 4*x[41] - 4*x[42] - 4*x[43] == 0)
    m.Equation(x[19] - x[15] - x[16] - x[17] - x[18] == 0)
    m.Equation(x[0] - x[46] - x[64] == 0)
    m.Equation(x[1] - x[48] - x[65] == 0)
    m.Equation(x[2] - x[49] + x[61] == 0)
    m.Equation(x[3] - x[50] + x[62] == 0)
    m.Equation(x[4] - x[51] - x[66] == 0)
    m.Equation(x[5] - x[52] + x[63] == 0)
    m.Equation(x[68] - 0.0916666666666667*x[6] - 0.0783333333333333*x[7] - 0.0883333333333333*x[8]
        - 0.176666666666667*x[9] - 0.211666666666667*x[10] - 0.1*x[11] - 0.19*x[12]
        - 0.00666666666666667*x[44] - 0.00666666666666667*x[45] == 0)
    m.Equation(x[46] - 1.5*x[6] == 0)
    m.Equation(x[47] - 6*x[7] == 0)
    m.Equation(x[48] - x[8] == 0)
    m.Equation(x[49] - 3*x[9] == 0)
    m.Equation(x[50] - 1.5*x[10] == 0)
    m.Equation(x[51] - 2*x[11] == 0)
    m.Equation(x[52] - 3*x[12] == 0)
    m.Equation(x[67] - 100*x[46] - 200*x[48] - 125*x[49] - 350*x[50] - 70*x[51] - 120*x[52] == 0)
    m.Equation(x[15] - 10*x[6] - 5*x[8] - 50*x[9] - 80*x[10] - 5*x[11] - 50*x[12] == 0)
    m.Equation(x[16] - 40*x[53] - 40*x[54] == 0)
    m.Equation(6*x[7] - 1.3*x[44] - 2*x[45] >= 0)
    m.Equation(1.75*x[6] - 1.6*x[44] - 0.8*x[45] >= 0)
    m.Equation(x[19] - x[13] - x[14] - x[18] == 0)
    m.Equation(140*x[64] - 40*x[61] - 300*x[62] - 60*x[63] + 270*x[65] + 85*x[66] + x[69] == 0)
    m.Equation(0.0462962962962963*x[0] + x[55] == 225)
    m.Equation(0.555555555555555*x[1] + x[56] == 700)
    m.Equation(0.178571428571429*x[2] + x[57] == 250)
    m.Equation(0.166666666666667*x[3] + x[58] == 700)
    m.Equation(0.0368421052631579*x[4] + x[59] == 210)
    m.Equation(0.2*x[5] + x[60] == 220)
    m.Minimize(x[19] - 225*x[0] - 700*x[1] - 250*x[2] - 700*x[3] - 210*x[4] - 220*x[5] - 40*x[61] - 300*x[62]
        - 60*x[63] + 140*x[64] + 270*x[65] + 85*x[66] + 0.0231481481481481*x[0]**2
        + 0.277777777777778*x[1]**2 + 0.0892857142857143*x[2]**2 + 0.0833333333333333*x[3]**2
        + 0.0184210526315789*x[4]**2 + 0.1*x[5]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
