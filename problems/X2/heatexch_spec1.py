"""heatexch_spec1

Set:          X2, MINLPLib
Application:  Heat Exchanger Network
Type:         MINLP, minimize
Solver size:  100 variables (12 integer), 64 equations, 44 slacks
Model:        56 variables, 64 constraints (20 equalities), 192 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division powers
Reference:    154997.3349, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       heatexch_spec1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(2800, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(1950, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(3600, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(1950, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(5)]
    x += [m.Var(240, lb=10) for _ in range(3)]
    x += [m.Var(300, lb=10) for _ in range(3)]
    x += [m.Var(180, lb=10) for _ in range(3)]
    x += [m.Var(240, lb=10) for _ in range(3)]
    x.append(m.Var(330, lb=10))
    x += [m.Var(270, lb=10) for _ in range(2)]
    x.append(m.Var(330, lb=10))
    x += [m.Var(650, lb=370, ub=650) for _ in range(3)]
    x += [m.Var(590, lb=370, ub=590) for _ in range(3)]
    x += [m.Var(410, lb=410, ub=650) for _ in range(3)]
    x += [m.Var(350, lb=350, ub=500) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(10*x[32] - x[0] - x[3] - 10*x[33] == 0)
    m.Equation(10*x[33] - x[1] - x[4] - 10*x[34] == 0)
    m.Equation(20*x[35] - x[6] - x[9] - 20*x[36] == 0)
    m.Equation(20*x[36] - x[7] - x[10] - 20*x[37] == 0)
    m.Equation(15*x[38] - x[0] - x[6] - 15*x[39] == 0)
    m.Equation(15*x[39] - x[1] - x[7] - 15*x[40] == 0)
    m.Equation(13*x[41] - x[3] - x[9] - 13*x[42] == 0)
    m.Equation(13*x[42] - x[4] - x[10] - 13*x[43] == 0)
    m.Equation(10*x[34] - x[12] == 3700)
    m.Equation(20*x[37] - x[13] == 7400)
    m.Equation(-x[0] - x[1] - x[3] - x[4] - x[12] == -2800)
    m.Equation(-x[6] - x[7] - x[9] - x[10] - x[13] == -4400)
    m.Equation(-x[14] - 15*x[38] == -9750)
    m.Equation(-x[15] - 13*x[41] == -6500)
    m.Equation(-x[0] - x[1] - x[6] - x[7] - x[14] == -3600)
    m.Equation(-x[3] - x[4] - x[9] - x[10] - x[15] == -1950)
    m.Equation(x[32] - x[33] >= 0)
    m.Equation(x[33] - x[34] >= 0)
    m.Equation(x[35] - x[36] >= 0)
    m.Equation(x[36] - x[37] >= 0)
    m.Equation(x[38] - x[39] >= 0)
    m.Equation(x[39] - x[40] >= 0)
    m.Equation(x[41] - x[42] >= 0)
    m.Equation(x[42] - x[43] >= 0)
    m.Equation(x[34] >= 370)
    m.Equation(x[37] >= 370)
    m.Equation(-x[38] >= -650)
    m.Equation(-x[41] >= -500)
    m.Equation(-x[32] == -650)
    m.Equation(-x[35] == -590)
    m.Equation(-x[40] == -410)
    m.Equation(-x[43] == -350)
    m.Equation(x[0] - 2800*x[44] <= 0)
    m.Equation(x[1] - 2800*x[45] <= 0)
    m.Equation(x[3] - 1950*x[46] <= 0)
    m.Equation(x[4] - 1950*x[47] <= 0)
    m.Equation(x[6] - 3600*x[48] <= 0)
    m.Equation(x[7] - 3600*x[49] <= 0)
    m.Equation(x[9] - 1950*x[50] <= 0)
    m.Equation(x[10] - 1950*x[51] <= 0)
    m.Equation(x[14] - 3600*x[54] <= 0)
    m.Equation(x[15] - 1950*x[55] <= 0)
    m.Equation(x[12] - 2800*x[52] <= 0)
    m.Equation(x[13] - 4400*x[53] <= 0)
    m.Equation(x[16] - x[32] + x[38] + 280*x[44] <= 280)
    m.Equation(x[17] - x[33] + x[39] + 280*x[45] <= 280)
    m.Equation(x[19] - x[32] + x[41] + 130*x[46] <= 130)
    m.Equation(x[20] - x[33] + x[42] + 130*x[47] <= 130)
    m.Equation(x[22] - x[35] + x[38] + 280*x[48] <= 280)
    m.Equation(x[23] - x[36] + x[39] + 280*x[49] <= 280)
    m.Equation(x[25] - x[35] + x[41] + 130*x[50] <= 130)
    m.Equation(x[26] - x[36] + x[42] + 130*x[51] <= 130)
    m.Equation(x[17] - x[33] + x[39] + 280*x[44] <= 280)
    m.Equation(x[18] - x[34] + x[40] + 280*x[45] <= 280)
    m.Equation(x[20] - x[33] + x[42] + 130*x[46] <= 130)
    m.Equation(x[21] - x[34] + x[43] + 130*x[47] <= 130)
    m.Equation(x[23] - x[36] + x[39] + 280*x[48] <= 280)
    m.Equation(x[24] - x[37] + x[40] + 280*x[49] <= 280)
    m.Equation(x[26] - x[36] + x[42] + 130*x[50] <= 130)
    m.Equation(x[27] - x[37] + x[43] + 130*x[51] <= 130)
    m.Equation(x[28] - x[34] <= -320)
    m.Equation(x[29] - x[37] <= -320)
    m.Equation(x[30] + x[38] <= 680)
    m.Equation(x[31] + x[41] <= 680)
    m.Minimize(5500*x[44] + 5500*x[45] + 5500*x[46] + 5500*x[47] + 5500*x[48] + 5500*x[49] + 5500*x[50] + 5500*x[51]
        + 5500*x[52] + 5500*x[53] + 5500*x[54] + 5500*x[55]
        + 150*((2*x[0]/((0.5*(x[16]*x[17]*(x[16] + x[17])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (2*x[1]/((0.5*(x[17]*x[18]*(x[17] + x[18])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (199.970793713208*x[2] + 1e-06)**1
        + (2*x[3]/((0.5*(x[19]*x[20]*(x[19] + x[20])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (2*x[4]/((0.5*(x[20]*x[21]*(x[20] + x[21])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (199.970793713208*x[5] + 1e-06)**1
        + (2*x[6]/((0.5*(x[22]*x[23]*(x[22] + x[23])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (2*x[7]/((0.5*(x[23]*x[24]*(x[23] + x[24])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (199.970793713208*x[8] + 1e-06)**1
        + (2*x[9]/((0.5*(x[25]*x[26]*(x[25] + x[26])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (2*x[10]/((0.5*(x[26]*x[27]*(x[26] + x[27])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**1
        + (199.970793713208*x[11] + 1e-06)**1)
        + 150*(1.2*x[14]/(30*(x[30]*(0.5*x[30] + 15)) + 1e-06)**0.33333
        + 1.2*x[15]/(180*(x[31]*(0.5*x[31] + 90)) + 1e-06)**0.33333 + 2e-06)**1
        + 80*x[14] + 80*x[15]
        + 150*((2*x[12]/(35*(x[28]*(x[28] + 70)) + 1e-06)**0.33333 + 1e-06)**1
        + (2*x[13]/(35*(x[29]*(x[29] + 70)) + 1e-06)**0.33333 + 1e-06)**1)
        + 15*x[12] + 15*x[13])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
