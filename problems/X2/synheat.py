"""synheat

Set:          X2, MINLPLib
Application:  Simultaneous Optimization for HEN Synthesis
Type:         MINLP, minimize
Solver size:  100 variables (12 integer), 64 equations, 44 slacks
Model:        56 variables, 64 constraints (20 equalities), 196 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division powers
Reference:    154997.3349, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       synheat.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(2800, lb=0) for _ in range(2)]
    x += [m.Var(1950, lb=0) for _ in range(2)]
    x += [m.Var(3600, lb=0) for _ in range(2)]
    x += [m.Var(1950, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(4)]
    x += [m.Var(240, lb=10) for _ in range(3)]
    x += [m.Var(300, lb=10) for _ in range(3)]
    x += [m.Var(180, lb=10) for _ in range(3)]
    x += [m.Var(240, lb=10) for _ in range(3)]
    x.append(m.Var(330, lb=10))
    x += [m.Var(270, lb=10) for _ in range(2)]
    x.append(m.Var(330, lb=10))
    x += [m.Var(370, lb=370, ub=650) for _ in range(3)]
    x += [m.Var(370, lb=370, ub=590) for _ in range(3)]
    x += [m.Var(410, lb=410, ub=650) for _ in range(3)]
    x += [m.Var(350, lb=350, ub=500) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(10*x[28] - x[0] - x[2] - 10*x[29] == 0)
    m.Equation(10*x[29] - x[1] - x[3] - 10*x[30] == 0)
    m.Equation(20*x[31] - x[4] - x[6] - 20*x[32] == 0)
    m.Equation(20*x[32] - x[5] - x[7] - 20*x[33] == 0)
    m.Equation(10*x[30] - x[8] == 3700)
    m.Equation(20*x[33] - x[9] == 7400)
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[8] == -2800)
    m.Equation(-x[4] - x[5] - x[6] - x[7] - x[9] == -4400)
    m.Equation(15*x[34] - x[0] - x[4] - 15*x[35] == 0)
    m.Equation(15*x[35] - x[1] - x[5] - 15*x[36] == 0)
    m.Equation(13*x[37] - x[2] - x[6] - 13*x[38] == 0)
    m.Equation(13*x[38] - x[3] - x[7] - 13*x[39] == 0)
    m.Equation(-x[10] - 15*x[34] == -9750)
    m.Equation(-x[11] - 13*x[37] == -6500)
    m.Equation(-x[0] - x[1] - x[4] - x[5] - x[10] == -3600)
    m.Equation(-x[2] - x[3] - x[6] - x[7] - x[11] == -1950)
    m.Equation(x[28] - x[29] >= 0)
    m.Equation(x[29] - x[30] >= 0)
    m.Equation(x[31] - x[32] >= 0)
    m.Equation(x[32] - x[33] >= 0)
    m.Equation(x[34] - x[35] >= 0)
    m.Equation(x[35] - x[36] >= 0)
    m.Equation(x[37] - x[38] >= 0)
    m.Equation(x[38] - x[39] >= 0)
    m.Equation(x[30] >= 370)
    m.Equation(x[33] >= 370)
    m.Equation(-x[34] >= -650)
    m.Equation(-x[37] >= -500)
    m.Equation(-x[28] == -650)
    m.Equation(-x[31] == -590)
    m.Equation(-x[36] == -410)
    m.Equation(-x[39] == -350)
    m.Equation(x[0] - 2800*x[44] <= 0)
    m.Equation(x[1] - 2800*x[45] <= 0)
    m.Equation(x[2] - 1950*x[46] <= 0)
    m.Equation(x[3] - 1950*x[47] <= 0)
    m.Equation(x[4] - 3600*x[48] <= 0)
    m.Equation(x[5] - 3600*x[49] <= 0)
    m.Equation(x[6] - 1950*x[50] <= 0)
    m.Equation(x[7] - 1950*x[51] <= 0)
    m.Equation(x[10] - 3600*x[54] <= 0)
    m.Equation(x[11] - 1950*x[55] <= 0)
    m.Equation(x[8] - 2800*x[52] <= 0)
    m.Equation(x[9] - 4400*x[53] <= 0)
    m.Equation(x[12] - x[28] + x[34] + 280*x[44] <= 280)
    m.Equation(x[13] - x[29] + x[35] + 280*x[45] <= 280)
    m.Equation(x[15] - x[28] + x[37] + 130*x[46] <= 130)
    m.Equation(x[16] - x[29] + x[38] + 130*x[47] <= 130)
    m.Equation(x[18] - x[31] + x[34] + 280*x[48] <= 280)
    m.Equation(x[19] - x[32] + x[35] + 280*x[49] <= 280)
    m.Equation(x[21] - x[31] + x[37] + 130*x[50] <= 130)
    m.Equation(x[22] - x[32] + x[38] + 130*x[51] <= 130)
    m.Equation(x[13] - x[29] + x[35] + 280*x[44] <= 280)
    m.Equation(x[14] - x[30] + x[36] + 280*x[45] <= 280)
    m.Equation(x[16] - x[29] + x[38] + 130*x[46] <= 130)
    m.Equation(x[17] - x[30] + x[39] + 130*x[47] <= 130)
    m.Equation(x[19] - x[32] + x[35] + 280*x[48] <= 280)
    m.Equation(x[20] - x[33] + x[36] + 280*x[49] <= 280)
    m.Equation(x[22] - x[32] + x[38] + 130*x[50] <= 130)
    m.Equation(x[23] - x[33] + x[39] + 130*x[51] <= 130)
    m.Equation(x[24] - x[30] <= -320)
    m.Equation(x[25] - x[33] <= -320)
    m.Equation(x[26] + x[34] <= 680)
    m.Equation(x[27] + x[37] <= 680)
    m.Minimize(29995.6190569812*x[40] + 29995.6190569812*x[41] + 29995.6190569812*x[42] + 29995.6190569812*x[43]
        + 5500*x[44] + 5500*x[45] + 5500*x[46] + 5500*x[47] + 5500*x[48] + 5500*x[49] + 5500*x[50]
        + 5500*x[51] + 5500*x[52] + 5500*x[53] + 5500*x[54] + 5500*x[55]
        + 150*(2*x[0]/((0.5*(x[12]*x[13]*(x[12] + x[13])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[1]/((0.5*(x[13]*x[14]*(x[13] + x[14])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[2]/((0.5*(x[15]*x[16]*(x[15] + x[16])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[3]/((0.5*(x[16]*x[17]*(x[16] + x[17])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[4]/((0.5*(x[18]*x[19]*(x[18] + x[19])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[5]/((0.5*(x[19]*x[20]*(x[19] + x[20])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[6]/((0.5*(x[21]*x[22]*(x[21] + x[22])) + 1e-06)**0.33333 + 1e-06)
        + 2*x[7]/((0.5*(x[22]*x[23]*(x[22] + x[23])) + 1e-06)**0.33333 + 1e-06))
        + 150*(1.2*x[10]/(30*(x[26]*(0.5*x[26] + 15)) + 1e-06)**0.33333
        + 1.2*x[11]/(180*(x[27]*(0.5*x[27] + 90)) + 1e-06)**0.33333)
        + 150*(2*x[8]/(35*(x[24]*(x[24] + 70)) + 1e-06)**0.33333 + 2*x[9]/(35*(x[25]*(x[25] + 70)) + 1e-06)**0.33333)
        + 80*x[10] + 80*x[11] + 15*x[8] + 15*x[9] + 0.0024)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
