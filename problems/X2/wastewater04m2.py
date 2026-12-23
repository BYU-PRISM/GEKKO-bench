"""wastewater04m2

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  61 variables (0 integer), 65 equations, 6 slacks
Model:        55 variables, 65 constraints (59 equalities), 175 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    89.83606557, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastewater04m2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(55)]
    m.Equation(x[2]*x[6] - x[25] == 0)
    m.Equation(x[3]*x[6] - x[26] == 0)
    m.Equation(x[2]*x[7] - x[27] == 0)
    m.Equation(x[3]*x[7] - x[28] == 0)
    m.Equation(x[4]*x[8] - x[29] == 0)
    m.Equation(x[5]*x[8] - x[30] == 0)
    m.Equation(x[4]*x[9] - x[31] == 0)
    m.Equation(x[5]*x[9] - x[32] == 0)
    m.Equation(x[2]*x[10] - x[37] == 0)
    m.Equation(x[3]*x[10] - x[38] == 0)
    m.Equation(x[4]*x[11] - x[39] == 0)
    m.Equation(x[5]*x[11] - x[40] == 0)
    m.Equation(x[0]*x[6] - x[12] == 0)
    m.Equation(x[0]*x[7] - x[13] == 0)
    m.Equation(x[1]*x[8] - x[14] == 0)
    m.Equation(x[1]*x[9] - x[15] == 0)
    m.Equation(x[0]*x[10] - x[18] == 0)
    m.Equation(x[1]*x[11] - x[19] == 0)
    m.Equation(-x[16] - x[20] - x[21] == -40)
    m.Equation(-x[17] - x[22] - x[23] == -40)
    m.Equation(x[0] - x[12] - x[14] - x[20] - x[22] == 0)
    m.Equation(x[1] - x[13] - x[15] - x[21] - x[23] == 0)
    m.Equation(x[0] - x[12] - x[13] - x[18] == 0)
    m.Equation(x[1] - x[14] - x[15] - x[19] == 0)
    m.Equation(x[24] - x[16] - x[17] - x[18] - x[19] == 0)
    m.Equation(-x[33] - x[41] - x[43] == -4000)
    m.Equation(-x[34] - x[42] - x[44] == -800)
    m.Equation(-x[35] - x[45] - x[47] == -600)
    m.Equation(-x[36] - x[46] - x[48] == -8000)
    m.Equation(4000*x[51] - x[41] == 0)
    m.Equation(800*x[51] - x[42] == 0)
    m.Equation(4000*x[52] - x[43] == 0)
    m.Equation(800*x[52] - x[44] == 0)
    m.Equation(600*x[53] - x[45] == 0)
    m.Equation(8000*x[53] - x[46] == 0)
    m.Equation(600*x[54] - x[47] == 0)
    m.Equation(8000*x[54] - x[48] == 0)
    m.Equation(4000*x[49] - x[33] == 0)
    m.Equation(800*x[49] - x[34] == 0)
    m.Equation(600*x[50] - x[35] == 0)
    m.Equation(8000*x[50] - x[36] == 0)
    m.Equation(40*x[51] - x[20] == 0)
    m.Equation(40*x[52] - x[21] == 0)
    m.Equation(40*x[53] - x[22] == 0)
    m.Equation(40*x[54] - x[23] == 0)
    m.Equation(40*x[49] - x[16] == 0)
    m.Equation(40*x[50] - x[17] == 0)
    m.Equation(x[49] + x[51] + x[52] == 1)
    m.Equation(x[50] + x[53] + x[54] == 1)
    m.Equation(x[25] - 200*x[0] + x[29] + x[41] + x[45] <= 0)
    m.Equation(x[26] - 200*x[0] + x[30] + x[42] + x[46] <= 0)
    m.Equation(x[27] - 200*x[1] + x[31] + x[43] + x[47] <= 0)
    m.Equation(x[28] - 200*x[1] + x[32] + x[44] + x[48] <= 0)
    m.Equation(0.05*x[25] - x[2] + 0.05*x[29] + 0.05*x[41] + 0.05*x[45] == 0)
    m.Equation(x[26] - x[3] + x[30] + x[42] + x[46] == 0)
    m.Equation(x[27] - x[4] + x[31] + x[43] + x[47] == 0)
    m.Equation(0.024*x[28] - x[5] + 0.024*x[32] + 0.024*x[44] + 0.024*x[48] == 0)
    m.Equation(x[2] - x[25] - x[27] - x[37] == 0)
    m.Equation(x[3] - x[26] - x[28] - x[38] == 0)
    m.Equation(x[4] - x[29] - x[31] - x[39] == 0)
    m.Equation(x[5] - x[30] - x[32] - x[40] == 0)
    m.Equation(x[6] + x[7] + x[10] == 1)
    m.Equation(x[8] + x[9] + x[11] == 1)
    m.Equation(x[33] - 10*x[24] + x[35] + x[37] + x[39] <= 0)
    m.Equation(x[34] - 10*x[24] + x[36] + x[38] + x[40] <= 0)
    m.Minimize(x[0] + x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
