"""wastewater15m1

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  58 variables (0 integer), 40 equations, 12 slacks
Model:        46 variables, 40 constraints (28 equalities), 124 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    2446.428571, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastewater15m1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(46)]
    m.Equation(10*x[36] + 110*x[39] + 100*x[42] + x[18]*x[9] + x[21]*x[12] + x[24]*x[15] - x[30]*x[0] == 0)
    m.Equation(200*x[36] + 140*x[39] + 25*x[42] + x[18]*x[10] + x[21]*x[13] + x[24]*x[16] - x[30]*x[1] == 0)
    m.Equation(350*x[36] + 100*x[39] + 90*x[42] + x[18]*x[11] + x[21]*x[14] + x[24]*x[17] - x[30]*x[2] == 0)
    m.Equation(10*x[37] + 110*x[40] + 100*x[43] + x[19]*x[9] + x[22]*x[12] + x[25]*x[15] - x[31]*x[3] == 0)
    m.Equation(200*x[37] + 140*x[40] + 25*x[43] + x[19]*x[10] + x[22]*x[13] + x[25]*x[16] - x[31]*x[4] == 0)
    m.Equation(350*x[37] + 100*x[40] + 90*x[43] + x[19]*x[11] + x[22]*x[14] + x[25]*x[17] - x[31]*x[5] == 0)
    m.Equation(10*x[38] + 110*x[41] + 100*x[44] + x[20]*x[9] + x[23]*x[12] + x[26]*x[15] - x[32]*x[6] == 0)
    m.Equation(200*x[38] + 140*x[41] + 25*x[44] + x[20]*x[10] + x[23]*x[13] + x[26]*x[16] - x[32]*x[7] == 0)
    m.Equation(350*x[38] + 100*x[41] + 90*x[44] + x[20]*x[11] + x[23]*x[14] + x[26]*x[17] - x[32]*x[8] == 0)
    m.Equation(10*x[33] + 110*x[34] + 100*x[35] - 10*x[45] + x[27]*x[9] + x[28]*x[12] + x[29]*x[15] <= 0)
    m.Equation(200*x[33] + 140*x[34] + 25*x[35] - 15*x[45] + x[27]*x[10] + x[28]*x[13] + x[29]*x[16] <= 0)
    m.Equation(350*x[33] + 100*x[34] + 90*x[35] - 20*x[45] + x[27]*x[11] + x[28]*x[14] + x[29]*x[17] <= 0)
    m.Equation(-x[33] - x[36] - x[37] - x[38] == -150)
    m.Equation(-x[34] - x[39] - x[40] - x[41] == -70)
    m.Equation(-x[35] - x[42] - x[43] - x[44] == -900)
    m.Equation(x[30] - x[18] - x[21] - x[24] - x[36] - x[39] - x[42] == 0)
    m.Equation(x[31] - x[19] - x[22] - x[25] - x[37] - x[40] - x[43] == 0)
    m.Equation(x[32] - x[20] - x[23] - x[26] - x[38] - x[41] - x[44] == 0)
    m.Equation(x[30] - x[18] - x[19] - x[20] - x[27] == 0)
    m.Equation(x[31] - x[21] - x[22] - x[23] - x[28] == 0)
    m.Equation(x[32] - x[24] - x[25] - x[26] - x[29] == 0)
    m.Equation(x[45] - x[27] - x[28] - x[29] - x[33] - x[34] - x[35] == 0)
    m.Equation(x[0] <= 145)
    m.Equation(x[1] <= 400)
    m.Equation(x[2] <= 200)
    m.Equation(x[3] <= 110)
    m.Equation(x[4] <= 90)
    m.Equation(x[5] <= 120)
    m.Equation(x[6] <= 90)
    m.Equation(x[7] <= 100)
    m.Equation(x[8] <= 300)
    m.Equation(x[9] - 0.1*x[0] == 0)
    m.Equation(x[10] - x[1] == 0)
    m.Equation(x[11] - 0.3*x[2] == 0)
    m.Equation(x[12] - 0.3*x[3] == 0)
    m.Equation(x[13] - 0.1*x[4] == 0)
    m.Equation(x[14] - 0.6*x[5] == 0)
    m.Equation(x[15] - x[6] == 0)
    m.Equation(x[16] - 0.2*x[7] == 0)
    m.Equation(x[17] - x[8] == 0)
    m.Minimize(x[30] + x[31] + x[32])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
