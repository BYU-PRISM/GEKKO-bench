"""ex1233

Set:          X2, MINLPLib
Application:  Simultaneous Optimization for HEN Synthesis
Type:         MINLP, minimize
Solver size:  96 variables (12 integer), 64 equations, 44 slacks
Model:        52 variables, 64 constraints (20 equalities), 192 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division powers
Reference:    155010.6713, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex1233.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(10, lb=10) for _ in range(16)]
    x += [m.Var(370, lb=370, ub=650) for _ in range(3)]
    x += [m.Var(370, lb=370, ub=590) for _ in range(3)]
    x += [m.Var(410, lb=410, ub=650) for _ in range(3)]
    x += [m.Var(350, lb=350, ub=500) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[8] == 2800)
    m.Equation(x[4] + x[5] + x[6] + x[7] + x[9] == 4400)
    m.Equation(x[0] + x[1] + x[4] + x[5] + x[10] == 3600)
    m.Equation(x[2] + x[3] + x[6] + x[7] + x[11] == 1950)
    m.Equation(10*x[28] - x[0] - x[2] - 10*x[29] == 0)
    m.Equation(10*x[29] - x[1] - x[3] - 10*x[30] == 0)
    m.Equation(20*x[31] - x[4] - x[6] - 20*x[32] == 0)
    m.Equation(20*x[32] - x[5] - x[7] - 20*x[33] == 0)
    m.Equation(15*x[34] - x[0] - x[4] - 15*x[35] == 0)
    m.Equation(15*x[35] - x[1] - x[5] - 15*x[36] == 0)
    m.Equation(13*x[37] - x[2] - x[6] - 13*x[38] == 0)
    m.Equation(13*x[38] - x[3] - x[7] - 13*x[39] == 0)
    m.Equation(x[28] == 650)
    m.Equation(x[31] == 590)
    m.Equation(x[36] == 410)
    m.Equation(x[39] == 350)
    m.Equation(x[29] - x[28] <= 0)
    m.Equation(x[30] - x[29] <= 0)
    m.Equation(x[32] - x[31] <= 0)
    m.Equation(x[33] - x[32] <= 0)
    m.Equation(x[35] - x[34] <= 0)
    m.Equation(x[36] - x[35] <= 0)
    m.Equation(x[38] - x[37] <= 0)
    m.Equation(x[39] - x[38] <= 0)
    m.Equation(-x[30] <= -370)
    m.Equation(-x[33] <= -370)
    m.Equation(x[34] <= 650)
    m.Equation(x[37] <= 500)
    m.Equation(10*x[30] - x[8] == 3700)
    m.Equation(20*x[33] - x[9] == 7400)
    m.Equation(x[10] + 15*x[34] == 9750)
    m.Equation(x[11] + 13*x[37] == 6500)
    m.Equation(x[0] - 2800*x[40] <= 0)
    m.Equation(x[1] - 2800*x[41] <= 0)
    m.Equation(x[2] - 1950*x[42] <= 0)
    m.Equation(x[3] - 1950*x[43] <= 0)
    m.Equation(x[4] - 3600*x[44] <= 0)
    m.Equation(x[5] - 3600*x[45] <= 0)
    m.Equation(x[6] - 1950*x[46] <= 0)
    m.Equation(x[7] - 1950*x[47] <= 0)
    m.Equation(x[8] - 2800*x[48] <= 0)
    m.Equation(x[9] - 4400*x[49] <= 0)
    m.Equation(x[10] - 3600*x[50] <= 0)
    m.Equation(x[11] - 1950*x[51] <= 0)
    m.Equation(x[12] - x[28] + x[34] + 280*x[40] <= 280)
    m.Equation(x[13] - x[29] + x[35] + 130*x[41] <= 130)
    m.Equation(x[15] - x[28] + x[37] + 280*x[42] <= 280)
    m.Equation(x[16] - x[29] + x[38] + 150*x[43] <= 150)
    m.Equation(x[18] - x[31] + x[34] + 280*x[44] <= 280)
    m.Equation(x[19] - x[32] + x[35] + 130*x[45] <= 130)
    m.Equation(x[21] - x[31] + x[37] + 280*x[46] <= 280)
    m.Equation(x[22] - x[32] + x[38] + 150*x[47] <= 150)
    m.Equation(x[13] - x[29] + x[35] + 280*x[40] <= 280)
    m.Equation(x[14] - x[30] + x[36] + 130*x[41] <= 130)
    m.Equation(x[16] - x[29] + x[38] + 280*x[42] <= 280)
    m.Equation(x[17] - x[30] + x[39] + 150*x[43] <= 150)
    m.Equation(x[19] - x[32] + x[35] + 280*x[44] <= 280)
    m.Equation(x[20] - x[33] + x[36] + 130*x[45] <= 130)
    m.Equation(x[22] - x[32] + x[38] + 280*x[46] <= 280)
    m.Equation(x[23] - x[33] + x[39] + 150*x[47] <= 150)
    m.Equation(x[24] - x[30] <= -320)
    m.Equation(x[25] - x[33] <= -320)
    m.Equation(x[26] + x[34] <= 680)
    m.Equation(x[27] + x[37] <= 680)
    m.Minimize(5500*x[40] + 5500*x[41] + 5500*x[42] + 5500*x[43] + 5500*x[44] + 5500*x[45] + 5500*x[46] + 5500*x[47]
        + 5500*x[48] + 5500*x[49] + 5500*x[50] + 5500*x[51]
        + 300*x[0]/(0.5*(x[12]*x[13]*(x[12] + x[13])))**0.3333
        + 300*x[1]/(0.5*(x[13]*x[14]*(x[13] + x[14])))**0.3333
        + 300*x[2]/(0.5*(x[15]*x[16]*(x[15] + x[16])))**0.3333
        + 300*x[3]/(0.5*(x[16]*x[17]*(x[16] + x[17])))**0.3333
        + 300*x[4]/(0.5*(x[18]*x[19]*(x[18] + x[19])))**0.3333
        + 300*x[5]/(0.5*(x[19]*x[20]*(x[19] + x[20])))**0.3333
        + 300*x[6]/(0.5*(x[21]*x[22]*(x[21] + x[22])))**0.3333
        + 300*x[7]/(0.5*(x[22]*x[23]*(x[22] + x[23])))**0.3333
        + 300*x[8]/(35*(x[24]*(x[24] + 70)))**0.33333 + 300*x[9]/(35*(x[25]*(x[25] + 70)))**0.33333
        + 180*x[10]/(15*(x[26]*(x[26] + 30)))**0.33333 + 180*x[11]/(90*(x[27]*(x[27] + 180)))**0.33333
        + 80*x[10] + 80*x[11] + 15*x[8] + 15*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
