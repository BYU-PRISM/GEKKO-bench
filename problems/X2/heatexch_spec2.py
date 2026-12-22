"""heatexch_spec2

Set:          X2, MINLPLib
Application:  Heat Exchanger Network
Type:         MINLP, minimize
Solver size:  136 variables (16 integer), 90 equations, 60 slacks
Model:        76 variables, 90 constraints (30 equalities), 258 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division powers
Reference:    634977.8284, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       heatexch_spec2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1080, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(400, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(600, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(400, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(720, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(7)]
    x += [m.Var(210, lb=10) for _ in range(3)]
    x += [m.Var(190, lb=10) for _ in range(3)]
    x += [m.Var(170, lb=10) for _ in range(3)]
    x += [m.Var(90, lb=10) for _ in range(6)]
    x.append(m.Var(180, lb=10))
    x.append(m.Var(160, lb=10))
    x.append(m.Var(140, lb=10))
    x += [m.Var(60, lb=10) for _ in range(2)]
    x.append(m.Var(410, lb=10))
    x += [m.Var(500, lb=320, ub=500) for _ in range(3)]
    x += [m.Var(480, lb=380, ub=480) for _ in range(3)]
    x += [m.Var(460, lb=360, ub=460) for _ in range(3)]
    x += [m.Var(380, lb=360, ub=380) for _ in range(3)]
    x += [m.Var(380, lb=320, ub=380) for _ in range(3)]
    x += [m.Var(290, lb=290, ub=660) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    m.Equation(6*x[42] - x[0] - 6*x[43] == 0)
    m.Equation(6*x[43] - x[1] - 6*x[44] == 0)
    m.Equation(4*x[45] - x[3] - 4*x[46] == 0)
    m.Equation(4*x[46] - x[4] - 4*x[47] == 0)
    m.Equation(6*x[48] - x[6] - 6*x[49] == 0)
    m.Equation(6*x[49] - x[7] - 6*x[50] == 0)
    m.Equation(20*x[51] - x[9] - 20*x[52] == 0)
    m.Equation(20*x[52] - x[10] - 20*x[53] == 0)
    m.Equation(12*x[54] - x[12] - 12*x[55] == 0)
    m.Equation(12*x[55] - x[13] - 12*x[56] == 0)
    m.Equation(18*x[57] - x[0] - x[3] - x[6] - x[9] - x[12] - 18*x[58] == 0)
    m.Equation(18*x[58] - x[1] - x[4] - x[7] - x[10] - x[13] - 18*x[59] == 0)
    m.Equation(6*x[44] - x[15] == 1920)
    m.Equation(4*x[47] - x[16] == 1520)
    m.Equation(6*x[50] - x[17] == 2160)
    m.Equation(20*x[53] - x[18] == 7200)
    m.Equation(12*x[56] - x[19] == 3840)
    m.Equation(-x[0] - x[1] - x[15] == -1080)
    m.Equation(-x[3] - x[4] - x[16] == -400)
    m.Equation(-x[6] - x[7] - x[17] == -600)
    m.Equation(-x[9] - x[10] - x[18] == -400)
    m.Equation(-x[12] - x[13] - x[19] == -720)
    m.Equation(-x[20] - 18*x[57] == -11880)
    m.Equation(-x[0] - x[1] - x[3] - x[4] - x[6] - x[7] - x[9] - x[10] - x[12] - x[13] - x[20] == -6660)
    m.Equation(x[42] - x[43] >= 0)
    m.Equation(x[43] - x[44] >= 0)
    m.Equation(x[45] - x[46] >= 0)
    m.Equation(x[46] - x[47] >= 0)
    m.Equation(x[48] - x[49] >= 0)
    m.Equation(x[49] - x[50] >= 0)
    m.Equation(x[51] - x[52] >= 0)
    m.Equation(x[52] - x[53] >= 0)
    m.Equation(x[54] - x[55] >= 0)
    m.Equation(x[55] - x[56] >= 0)
    m.Equation(x[57] - x[58] >= 0)
    m.Equation(x[58] - x[59] >= 0)
    m.Equation(x[44] >= 320)
    m.Equation(x[47] >= 380)
    m.Equation(x[50] >= 360)
    m.Equation(x[53] >= 360)
    m.Equation(x[56] >= 320)
    m.Equation(-x[57] >= -660)
    m.Equation(-x[42] == -500)
    m.Equation(-x[45] == -480)
    m.Equation(-x[48] == -460)
    m.Equation(-x[51] == -380)
    m.Equation(-x[54] == -380)
    m.Equation(-x[59] == -290)
    m.Equation(x[0] - 1080*x[60] <= 0)
    m.Equation(x[1] - 1080*x[61] <= 0)
    m.Equation(x[3] - 400*x[62] <= 0)
    m.Equation(x[4] - 400*x[63] <= 0)
    m.Equation(x[6] - 600*x[64] <= 0)
    m.Equation(x[7] - 600*x[65] <= 0)
    m.Equation(x[9] - 400*x[66] <= 0)
    m.Equation(x[10] - 400*x[67] <= 0)
    m.Equation(x[12] - 720*x[68] <= 0)
    m.Equation(x[13] - 720*x[69] <= 0)
    m.Equation(x[20] - 6660*x[75] <= 0)
    m.Equation(x[15] - 1080*x[70] <= 0)
    m.Equation(x[16] - 400*x[71] <= 0)
    m.Equation(x[17] - 600*x[72] <= 0)
    m.Equation(x[18] - 400*x[73] <= 0)
    m.Equation(x[19] - 720*x[74] <= 0)
    m.Equation(x[21] - x[42] + x[57] + 340*x[60] <= 340)
    m.Equation(x[22] - x[43] + x[58] + 340*x[61] <= 340)
    m.Equation(x[24] - x[45] + x[57] + 280*x[62] <= 280)
    m.Equation(x[25] - x[46] + x[58] + 280*x[63] <= 280)
    m.Equation(x[27] - x[48] + x[57] + 300*x[64] <= 300)
    m.Equation(x[28] - x[49] + x[58] + 300*x[65] <= 300)
    m.Equation(x[30] - x[51] + x[57] + 300*x[66] <= 300)
    m.Equation(x[31] - x[52] + x[58] + 300*x[67] <= 300)
    m.Equation(x[33] - x[54] + x[57] + 340*x[68] <= 340)
    m.Equation(x[34] - x[55] + x[58] + 340*x[69] <= 340)
    m.Equation(x[22] - x[43] + x[58] + 340*x[60] <= 340)
    m.Equation(x[23] - x[44] + x[59] + 340*x[61] <= 340)
    m.Equation(x[25] - x[46] + x[58] + 280*x[62] <= 280)
    m.Equation(x[26] - x[47] + x[59] + 280*x[63] <= 280)
    m.Equation(x[28] - x[49] + x[58] + 300*x[64] <= 300)
    m.Equation(x[29] - x[50] + x[59] + 300*x[65] <= 300)
    m.Equation(x[31] - x[52] + x[58] + 300*x[66] <= 300)
    m.Equation(x[32] - x[53] + x[59] + 300*x[67] <= 300)
    m.Equation(x[34] - x[55] + x[58] + 340*x[68] <= 340)
    m.Equation(x[35] - x[56] + x[59] + 340*x[69] <= 340)
    m.Equation(x[36] - x[44] <= -320)
    m.Equation(x[37] - x[47] <= -320)
    m.Equation(x[38] - x[50] <= -320)
    m.Equation(x[39] - x[53] <= -320)
    m.Equation(x[40] - x[56] <= -320)
    m.Equation(x[41] + x[57] <= 700)
    m.Minimize(5500*x[60] + 5500*x[61] + 5500*x[62] + 5500*x[63] + 5500*x[64] + 5500*x[65] + 5500*x[66] + 5500*x[67]
        + 5500*x[68] + 5500*x[69] + 5500*x[70] + 5500*x[71] + 5500*x[72] + 5500*x[73] + 5500*x[74]
        + 5500*x[75]
        + 1200*((x[0]/((0.5*(x[21]*x[22]*(x[21] + x[22])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (x[1]/((0.5*(x[22]*x[23]*(x[22] + x[23])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (99.9853968566039*x[2] + 1e-06)**0.6
        + (x[3]/((0.5*(x[24]*x[25]*(x[24] + x[25])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (x[4]/((0.5*(x[25]*x[26]*(x[25] + x[26])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (99.9853968566039*x[5] + 1e-06)**0.6
        + (x[6]/((0.5*(x[27]*x[28]*(x[27] + x[28])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (x[7]/((0.5*(x[28]*x[29]*(x[28] + x[29])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (99.9853968566039*x[8] + 1e-06)**0.6
        + (x[9]/((0.5*(x[30]*x[31]*(x[30] + x[31])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (x[10]/((0.5*(x[31]*x[32]*(x[31] + x[32])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (99.9853968566039*x[11] + 1e-06)**0.6
        + (x[12]/((0.5*(x[33]*x[34]*(x[33] + x[34])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (x[13]/((0.5*(x[34]*x[35]*(x[34] + x[35])) + 1e-06)**0.33333 + 1e-06) + 1e-06)**0.6
        + (99.9853968566039*x[14] + 1e-06)**0.6)
        + 1200*(x[20]/(40*(x[41]*(0.5*x[41] + 20)) + 1e-06)**0.33333 + 1e-06)**0.6 + 140*x[20]
        + 1200*((x[15]/(10*(x[36]*(x[36] + 20)) + 1e-06)**0.33333 + 1e-06)**0.6
        + (x[16]/(40*(x[37]*(x[37] + 80)) + 1e-06)**0.33333 + 1e-06)**0.6
        + (x[17]/(30*(x[38]*(x[38] + 60)) + 1e-06)**0.33333 + 1e-06)**0.6
        + (x[18]/(30*(x[39]*(x[39] + 60)) + 1e-06)**0.33333 + 1e-06)**0.6
        + (x[19]/(10*(x[40]*(x[40] + 20)) + 1e-06)**0.33333 + 1e-06)**0.6)
        + 10*x[15] + 10*x[16] + 10*x[17] + 10*x[18] + 10*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
