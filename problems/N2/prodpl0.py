"""prodpl0

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  production planning problem in the computer industry
Type:         NLP, minimize
Solver size:  69 variables (0 integer), 29 equations, 9 slacks
Model:        60 variables, 29 constraints (20 equalities), 136 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    60.9192364567, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       prodpl0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(60)]
    m.Equation(0.010000000000000002*(x[0] + x[1])**2 - (x[2] + x[3] - x[0] + x[1])**2 >= 0)
    m.Equation(0.010000000000000002*(x[2] + x[3])**2 - (x[4] + x[5] - x[2] + x[3])**2 >= 0)
    m.Equation(0.010000000000000002*(x[4] + x[5])**2 - (x[6] + x[7] - x[4] + x[5])**2 >= 0)
    m.Equation(0.010000000000000002*(x[6] + x[7])**2 - (x[8] + x[9] - x[6] + x[7])**2 >= 0)
    m.Equation(-x[0] - x[1] - x[10] - x[11] >= -3)
    m.Equation(-x[2] - x[3] - x[12] - x[13] >= -6)
    m.Equation(-x[4] - x[5] - x[14] - x[15] >= -10)
    m.Equation(-x[6] - x[7] - x[16] - x[17] >= -2000)
    m.Equation(-x[8] - x[9] - x[18] - x[19] >= -18)
    m.Equation(x[10] - x[20] + x[21] == 1)
    m.Equation(x[11] - x[22] + x[23] == 1)
    m.Equation(x[0] - x[24] + x[25] == 1)
    m.Equation(x[1] - x[26] + x[27] == 1)
    m.Equation(x[12] + x[20] - x[28] + x[29] == 2.667)
    m.Equation(x[13] + x[22] - x[30] + x[31] == 1.667)
    m.Equation(x[2] + x[24] - x[32] + x[33] == 2.667)
    m.Equation(x[3] + x[26] - x[34] + x[35] == 3.333)
    m.Equation(x[14] + x[28] - x[36] + x[37] == 2.667)
    m.Equation(x[15] + x[30] - x[38] + x[39] == 2)
    m.Equation(x[4] + x[32] - x[40] + x[41] == 3)
    m.Equation(x[5] + x[34] - x[42] + x[43] == 3)
    m.Equation(x[16] + x[36] - x[44] + x[45] == 2.667)
    m.Equation(x[17] + x[38] - x[46] + x[47] == 2.667)
    m.Equation(x[6] + x[40] - x[48] + x[49] == 2.667)
    m.Equation(x[7] + x[42] - x[50] + x[51] == 2.667)
    m.Equation(x[18] + x[44] - x[52] + x[53] == 2.667)
    m.Equation(x[19] + x[46] - x[54] + x[55] == 2.333)
    m.Equation(x[8] + x[48] - x[56] + x[57] == 2.333)
    m.Equation(x[9] + x[50] - x[58] + x[59] == 2.333)
    m.Minimize(x[20] + 2*x[21] + 2*x[22] + 3*x[23] + 3*x[24] + 2*x[25] + 4*x[26] + 5*x[27] + x[28] + 2*x[29] + 2*x[30]
        + 3*x[31] + 3*x[32] + 2*x[33] + 4*x[34] + 5*x[35] + x[36] + 2*x[37] + 2*x[38] + 3*x[39] + 3*x[40]
        + 2*x[41] + 4*x[42] + 5*x[43] + x[44] + 2*x[45] + 2*x[46] + 3*x[47] + 3*x[48] + 2*x[49] + 4*x[50]
        + 5*x[51] + x[52] + 2*x[53] + 2*x[54] + 3*x[55] + 3*x[56] + 2*x[57] + 4*x[58] + 5*x[59])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
