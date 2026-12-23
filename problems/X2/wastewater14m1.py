"""wastewater14m1

Set:          X2, MINLPLib
Application:  Waste Water Treatment
Type:         NLP, minimize
Solver size:  86 variables (0 integer), 46 equations, 12 slacks
Model:        74 variables, 46 constraints (34 equalities), 180 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    513.0008681, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       wastewater14m1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1000000) for _ in range(74)]
    m.Equation(10*x[58] + 110*x[63] + 100*x[68] + x[20]*x[10] + x[25]*x[12] + x[30]*x[14] + x[35]*x[16] + x[40]*x[18]
        - x[50]*x[0] == 0)
    m.Equation(200*x[58] + 140*x[63] + 25*x[68] + x[20]*x[11] + x[25]*x[13] + x[30]*x[15] + x[35]*x[17] + x[40]*x[19]
        - x[50]*x[1] == 0)
    m.Equation(10*x[59] + 110*x[64] + 100*x[69] + x[21]*x[10] + x[26]*x[12] + x[31]*x[14] + x[36]*x[16] + x[41]*x[18]
        - x[51]*x[2] == 0)
    m.Equation(200*x[59] + 140*x[64] + 25*x[69] + x[21]*x[11] + x[26]*x[13] + x[31]*x[15] + x[36]*x[17] + x[41]*x[19]
        - x[51]*x[3] == 0)
    m.Equation(10*x[60] + 110*x[65] + 100*x[70] + x[22]*x[10] + x[27]*x[12] + x[32]*x[14] + x[37]*x[16] + x[42]*x[18]
        - x[52]*x[4] == 0)
    m.Equation(200*x[60] + 140*x[65] + 25*x[70] + x[22]*x[11] + x[27]*x[13] + x[32]*x[15] + x[37]*x[17] + x[42]*x[19]
        - x[52]*x[5] == 0)
    m.Equation(10*x[61] + 110*x[66] + 100*x[71] + x[23]*x[10] + x[28]*x[12] + x[33]*x[14] + x[38]*x[16] + x[43]*x[18]
        - x[53]*x[6] == 0)
    m.Equation(200*x[61] + 140*x[66] + 25*x[71] + x[23]*x[11] + x[28]*x[13] + x[33]*x[15] + x[38]*x[17] + x[43]*x[19]
        - x[53]*x[7] == 0)
    m.Equation(10*x[62] + 110*x[67] + 100*x[72] + x[24]*x[10] + x[29]*x[12] + x[34]*x[14] + x[39]*x[16] + x[44]*x[18]
        - x[54]*x[8] == 0)
    m.Equation(200*x[62] + 140*x[67] + 25*x[72] + x[24]*x[11] + x[29]*x[13] + x[34]*x[15] + x[39]*x[17] + x[44]*x[19]
        - x[54]*x[9] == 0)
    m.Equation(10*x[55] + 110*x[56] + 100*x[57] - 10*x[73] + x[45]*x[10] + x[46]*x[12] + x[47]*x[14] + x[48]*x[16]
        + x[49]*x[18] <= 0)
    m.Equation(200*x[55] + 140*x[56] + 25*x[57] - 5*x[73] + x[45]*x[11] + x[46]*x[13] + x[47]*x[15] + x[48]*x[17]
        + x[49]*x[19] <= 0)
    m.Equation(-x[55] - x[58] - x[59] - x[60] - x[61] - x[62] == -50)
    m.Equation(-x[56] - x[63] - x[64] - x[65] - x[66] - x[67] == -120)
    m.Equation(-x[57] - x[68] - x[69] - x[70] - x[71] - x[72] == -70)
    m.Equation(x[50] - x[20] - x[25] - x[30] - x[35] - x[40] - x[58] - x[63] - x[68] == 0)
    m.Equation(x[51] - x[21] - x[26] - x[31] - x[36] - x[41] - x[59] - x[64] - x[69] == 0)
    m.Equation(x[52] - x[22] - x[27] - x[32] - x[37] - x[42] - x[60] - x[65] - x[70] == 0)
    m.Equation(x[53] - x[23] - x[28] - x[33] - x[38] - x[43] - x[61] - x[66] - x[71] == 0)
    m.Equation(x[54] - x[24] - x[29] - x[34] - x[39] - x[44] - x[62] - x[67] - x[72] == 0)
    m.Equation(x[50] - x[20] - x[21] - x[22] - x[23] - x[24] - x[45] == 0)
    m.Equation(x[51] - x[25] - x[26] - x[27] - x[28] - x[29] - x[46] == 0)
    m.Equation(x[52] - x[30] - x[31] - x[32] - x[33] - x[34] - x[47] == 0)
    m.Equation(x[53] - x[35] - x[36] - x[37] - x[38] - x[39] - x[48] == 0)
    m.Equation(x[54] - x[40] - x[41] - x[42] - x[43] - x[44] - x[49] == 0)
    m.Equation(x[73] - x[45] - x[46] - x[47] - x[48] - x[49] - x[55] - x[56] - x[57] == 0)
    m.Equation(x[0] <= 145)
    m.Equation(x[1] <= 400)
    m.Equation(x[2] <= 110)
    m.Equation(x[3] <= 90)
    m.Equation(x[4] <= 90)
    m.Equation(x[5] <= 100)
    m.Equation(x[6] <= 200)
    m.Equation(x[7] <= 90)
    m.Equation(x[8] <= 50)
    m.Equation(x[9] <= 80)
    m.Equation(x[10] - 0.1*x[0] == 0)
    m.Equation(x[11] - x[1] == 0)
    m.Equation(x[12] - 0.3*x[2] == 0)
    m.Equation(x[13] - 0.1*x[3] == 0)
    m.Equation(x[14] - x[4] == 0)
    m.Equation(x[15] - 0.2*x[5] == 0)
    m.Equation(x[16] - 0.5*x[6] == 0)
    m.Equation(x[17] - x[7] == 0)
    m.Equation(x[18] - 0.35*x[8] == 0)
    m.Equation(x[19] - 0.4*x[9] == 0)
    m.Minimize(x[50] + x[51] + x[52] + x[53] + x[54])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
