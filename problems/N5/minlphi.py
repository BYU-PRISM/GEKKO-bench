"""minlphi

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  heat integrated distillation sequences
Type:         NLP, minimize
Solver size:  116 variables (0 integer), 79 equations, 52 slacks
Model:        64 variables, 79 constraints (27 equalities), 186 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: sqrt division
Reference:    582.236140489, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       minlphi.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(390, lb=326))
    x.append(m.Var(0, lb=0, ub=304))
    x.append(m.Var(360, lb=326))
    x.append(m.Var(0, lb=0, ub=304))
    x.append(m.Var(396, lb=0))
    x += [m.Var(0, lb=0) for _ in range(19)]
    x.append(m.Var(410, lb=0, ub=1000))
    x.append(m.Var(0, lb=0, ub=1000))
    x.append(m.Var(380, lb=0, ub=1000))
    x.append(m.Var(0, lb=0, ub=1000))
    x.append(m.Var(76, lb=0))
    x.append(m.Var(1, lb=0))
    x.append(m.Var(26, lb=0))
    x.append(m.Var(1, lb=0))
    x += [m.Var(0, lb=0) for _ in range(32)]
    m.Equation(x[28] - 0.333333333333333*x[0] - x[40] + x[44] - 0.666666666666667*m.sqrt((x[0] - 305)*(x[0] - 325)) == -105)
    m.Equation(x[29] - 0.333333333333333*x[1] - x[41] + x[45] - 0.666666666666667*m.sqrt((x[1] - 305)*(x[1] - 325)) == -105)
    m.Equation(x[30] - 0.333333333333333*x[2] - x[42] + x[46] - 0.666666666666667*m.sqrt((x[2] - 305)*(x[2] - 325)) == -105)
    m.Equation(x[31] - 0.333333333333333*x[3] - x[43] + x[47] - 0.666666666666667*m.sqrt((x[3] - 305)*(x[3] - 325)) == -105)
    m.Equation(x[40] + x[48] + x[52] <= 0)
    m.Equation(x[41] + x[49] + x[53] <= 1500)
    m.Equation(x[42] + x[50] + x[54] <= 0)
    m.Equation(x[43] + x[51] + x[55] <= 1500)
    m.Equation(x[44] + x[56] + x[60] <= 0)
    m.Equation(x[45] + x[57] + x[61] <= 1500)
    m.Equation(x[46] + x[58] + x[62] <= 0)
    m.Equation(x[47] + x[59] + x[63] <= 1500)
    m.Equation(x[0] + x[24] + x[28] <= 1500)
    m.Equation(x[1] + x[25] + x[29] <= 0)
    m.Equation(x[2] + x[26] + x[30] <= 1500)
    m.Equation(x[3] + x[27] + x[31] <= 0)
    m.Equation(0.9*x[5] - x[7] == 0)
    m.Equation(0.2*x[4] - x[6] == 0)
    m.Equation(x[4] + x[5] == 396)
    m.Equation(x[4] <= 1500)
    m.Equation(x[5] <= 0)
    m.Equation(x[6] <= 1500)
    m.Equation(x[7] <= 0)
    m.Equation(x[36] - 0.0225*x[0] - x[56] + x[60] == 24.7068)
    m.Equation(x[37] - 0.013*x[1] - x[57] + x[61] == 20.54087)
    m.Equation(x[38] - 0.0043*x[2] - x[58] + x[62] == 2.239778)
    m.Equation(x[39] - 0.0156*x[3] - x[59] + x[63] == 29.766048)
    m.Equation(x[32] - x[36] == 0)
    m.Equation(x[33] - x[37] == 0)
    m.Equation(x[34] - x[38] == 0)
    m.Equation(x[35] - x[39] == 0)
    m.Equation(x[36] - x[8] - x[20] == 0)
    m.Equation(x[37] - x[9] - x[21] == 0)
    m.Equation(x[38] - x[10] - x[22] == 0)
    m.Equation(x[39] - x[11] - x[23] == 0)
    m.Equation(x[32] - x[10] - x[12] - x[16] == 0)
    m.Equation(x[33] - x[11] - x[13] - x[17] == 0)
    m.Equation(x[34] - x[8] - x[14] - x[18] == 0)
    m.Equation(x[35] - x[9] - x[15] - x[19] == 0)
    m.Equation(-x[0] <= -341.92)
    m.Equation(-x[1] <= 1156.99)
    m.Equation(-x[2] <= -353.54)
    m.Equation(-x[3] <= 1158.08)
    m.Equation(x[24] <= 411)
    m.Equation(x[25] <= 411)
    m.Equation(x[26] <= 411)
    m.Equation(x[27] <= 411)
    m.Equation(x[24] - 1.028*x[0] - x[48] + x[52] == -341.95276)
    m.Equation(x[25] - 1.05*x[1] - x[49] + x[53] == -347.9205)
    m.Equation(x[26] - 1.029*x[2] - x[50] + x[54] == -355.03666)
    m.Equation(x[27] - 1.005*x[3] - x[51] + x[55] == -334.4486)
    m.Equation(x[26] - x[0] <= -10)
    m.Equation(x[27] - x[1] <= 1490)
    m.Equation(x[24] - x[2] <= 1490)
    m.Equation(x[25] - x[3] <= 1490)
    m.Equation(x[24] <= 1863)
    m.Equation(x[25] <= 1863)
    m.Equation(x[26] <= 1863)
    m.Equation(x[27] <= 1863)
    m.Equation(x[8] <= 1500)
    m.Equation(x[9] <= 0)
    m.Equation(x[10] <= 0)
    m.Equation(x[11] <= 0)
    m.Equation(x[12] <= 1500)
    m.Equation(x[13] <= 0)
    m.Equation(x[14] <= 0)
    m.Equation(x[15] <= 0)
    m.Equation(x[16] <= 0)
    m.Equation(x[17] <= 0)
    m.Equation(x[18] <= 0)
    m.Equation(x[19] <= 0)
    m.Equation(x[20] <= 1500)
    m.Equation(x[21] <= 0)
    m.Equation(x[22] <= 1500)
    m.Equation(x[23] <= 0)
    m.Equation(x[32] + x[36] <= 1500)
    m.Equation(x[33] + x[37] <= 0)
    m.Equation(x[34] + x[38] <= 1500)
    m.Equation(x[35] + x[39] <= 0)
    m.Minimize(12.95216*x[12] + 12.95216*x[13] + 12.95216*x[14] + 12.95216*x[15] + 4.75228*x[16] + 4.75228*x[17]
        + 4.75228*x[18] + 4.75228*x[19] + 2.418*x[20] + 2.418*x[21] + 2.418*x[22] + 2.418*x[23]
        + 0.4*((0.003375*x[0] - 1.15398)*x[4]) + 0.4*((0.000893*x[1] - 0.30630793)*x[5])
        + 0.4*((0.004458*x[2] - 1.57608132)*x[6]) + 0.4*((0.003176*x[3] - 1.08593792)*x[7])
        + 0.4*(31.8928571428571*x[8]/(x[0] - x[26])) + 0.4*(31.8928571428571*x[9]/(x[1] - x[27] + 1))
        + 0.4*(31.8928571428571*x[10]/(x[2] - x[24])) + 0.4*(31.8928571428571*x[11]/(x[3] - x[25] + 1))
        + 0.4*(31.8928571428571*x[20]/x[28]) + 0.4*(31.8928571428571*x[21]/(x[29] + 1))
        + 0.4*(31.8928571428571*x[22]/x[30]) + 0.4*(31.8928571428571*x[23]/(x[31] + 1))
        + 0.4*(31.8928571428571*x[12]/(421 - x[24])) + 0.4*(31.8928571428571*x[13]/(421 - x[25]))
        + 0.4*(31.8928571428571*x[14]/(421 - x[26])) + 0.4*(31.8928571428571*x[15]/(421 - x[27]))
        + 0.4*(31.8928571428571*x[16]/(373 - x[24])) + 0.4*(31.8928571428571*x[17]/(373 - x[25]))
        + 0.4*(31.8928571428571*x[18]/(373 - x[26])) + 0.4*(31.8928571428571*x[19]/(373 - x[27])) + 67.56864)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
