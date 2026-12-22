"""ex5_3_3

Set:          X2, MINLPLib
Application:  nonsharp separation network design
Type:         NLP, minimize
Solver size:  62 variables (0 integer), 53 equations, 0 slacks
Model:        62 variables, 53 constraints (53 equalities), 87 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    3.234018224, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex5_3_3.nl
Also in:      N5/ex5_3_3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=600) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=600) for _ in range(18)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(21)]
    x += [m.Var(0, lb=0, ub=600) for _ in range(11)]
    m.Equation(x[12]*x[31] - 0.85*(x[0]*x[3]) == 0)
    m.Equation(x[18]*x[39] - 0.85*(x[1]*x[7]) == 0)
    m.Equation(x[24]*x[47] - x[2]*x[11] == 0)
    m.Equation(x[14]*x[34] - x[0]*x[4] == 0)
    m.Equation(x[21]*x[42] - 0.85*(x[1]*x[8]) == 0)
    m.Equation(x[28]*x[50] - 0.85*(x[2]*x[44]) == 0)
    m.Equation(x[0]*x[3] - x[12]*x[31] - x[14]*x[33] == 0)
    m.Equation(x[0]*x[4] - x[12]*x[32] - x[14]*x[34] == 0)
    m.Equation(x[0]*x[5] - x[14]*x[35] == 0)
    m.Equation(x[0]*x[30] - x[14]*x[36] == 0)
    m.Equation(x[1]*x[6] - x[18]*x[38] == 0)
    m.Equation(x[1]*x[7] - x[18]*x[39] - x[21]*x[41] == 0)
    m.Equation(x[1]*x[8] - x[18]*x[40] - x[21]*x[42] == 0)
    m.Equation(x[1]*x[37] - x[21]*x[43] == 0)
    m.Equation(x[2]*x[9] - x[24]*x[45] == 0)
    m.Equation(x[2]*x[10] - x[24]*x[46] == 0)
    m.Equation(x[2]*x[11] - x[24]*x[47] - x[28]*x[49] == 0)
    m.Equation(x[2]*x[44] - x[24]*x[48] - x[28]*x[50] == 0)
    m.Equation(0.25*x[51] + x[19]*x[38] + x[25]*x[45] - x[0]*x[3] == 0)
    m.Equation(0.333*x[51] + x[19]*x[39] + x[25]*x[46] - x[0]*x[4] == 0)
    m.Equation(0.167*x[51] + x[19]*x[40] + x[25]*x[47] - x[0]*x[5] == 0)
    m.Equation(0.25*x[51] + x[25]*x[48] - x[0]*x[30] == 0)
    m.Equation(0.25*x[52] + x[15]*x[33] + x[26]*x[45] - x[1]*x[6] == 0)
    m.Equation(0.333*x[52] + x[15]*x[34] + x[26]*x[46] - x[1]*x[7] == 0)
    m.Equation(0.167*x[52] + x[15]*x[35] + x[26]*x[47] - x[1]*x[8] == 0)
    m.Equation(0.25*x[52] + x[15]*x[36] + x[26]*x[48] - x[1]*x[37] == 0)
    m.Equation(0.25*x[53] + x[16]*x[33] - x[2]*x[9] == 0)
    m.Equation(0.333*x[53] + x[16]*x[34] + x[22]*x[41] - x[2]*x[10] == 0)
    m.Equation(0.167*x[53] + x[16]*x[35] + x[22]*x[42] - x[2]*x[11] == 0)
    m.Equation(0.25*x[53] + x[16]*x[36] + x[22]*x[43] - x[2]*x[44] == 0)
    m.Equation(0.25*x[54] + x[13]*x[31] + x[17]*x[33] + x[20]*x[38] + x[27]*x[45] == 50)
    m.Equation(0.222*x[54] + x[13]*x[32] + x[17]*x[34] + x[20]*x[39] + x[23]*x[41] + x[27]*x[46] == 100)
    m.Equation(0.167*x[54] + x[17]*x[35] + x[20]*x[40] + x[23]*x[42] + x[27]*x[47] + x[29]*x[49] == 40)
    m.Equation(0.25*x[54] + x[17]*x[36] + x[23]*x[43] + x[27]*x[48] + x[29]*x[50] == 100)
    m.Equation(x[51] + x[52] + x[53] + x[54] + x[55] == 600)
    m.Equation(x[0] - x[19] - x[25] - x[51] == 0)
    m.Equation(x[1] - x[15] - x[26] - x[52] == 0)
    m.Equation(x[2] - x[16] - x[22] - x[53] == 0)
    m.Equation(x[12] - x[13] - x[56] == 0)
    m.Equation(x[14] - x[15] - x[16] - x[17] - x[57] == 0)
    m.Equation(x[18] - x[19] - x[20] - x[58] == 0)
    m.Equation(x[21] - x[22] - x[23] - x[59] == 0)
    m.Equation(x[24] - x[25] - x[26] - x[27] - x[60] == 0)
    m.Equation(x[28] - x[29] - x[61] == 0)
    m.Equation(x[3] + x[4] + x[5] + x[30] == 1)
    m.Equation(x[31] + x[32] == 1)
    m.Equation(x[33] + x[34] + x[35] + x[36] == 1)
    m.Equation(x[6] + x[7] + x[8] + x[37] == 1)
    m.Equation(x[38] + x[39] + x[40] == 1)
    m.Equation(x[41] + x[42] + x[43] == 1)
    m.Equation(x[9] + x[10] + x[11] + x[44] == 1)
    m.Equation(x[45] + x[46] + x[47] + x[48] == 1)
    m.Equation(x[49] + x[50] == 1)
    m.Minimize((0.0016446*x[3] + 0.0018611*x[4] + 0.001262*x[5] + 0.00132223)*x[0]
        + (0.0015625*x[6] + 0.0091604*x[7] + 0.0076758*x[8] - 9.40700000000017e-05)*x[1]
        + (0.00457315 - 0.001748*x[9] - 0.0002583*x[10] - 0.0004691*x[11])*x[2] + 1.68776)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
