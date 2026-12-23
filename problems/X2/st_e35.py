"""st_e35

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  56 variables (7 integer), 39 equations, 24 slacks
Model:        32 variables, 39 constraints (15 equalities), 114 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: division powers
Reference:    64868.07684, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       st_e35.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.01, lb=0.01, ub=1000) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=1620) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=360) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1980))
    x.append(m.Var(0, lb=0, ub=1620))
    x.append(m.Var(0, lb=0, ub=360))
    x += [m.Var(0, lb=0, ub=600) for _ in range(2)]
    x.append(m.Var(350, lb=350, ub=600))
    x.append(m.Var(0, lb=0, ub=430))
    x += [m.Var(0, lb=0, ub=600) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=368))
    x += [m.Var(0, lb=0, ub=600) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(7)]
    m.Equation(x[9] + x[10] + x[11] + x[12] + x[13] == 1980)
    m.Equation(x[9] + x[10] + x[14] == 1620)
    m.Equation(x[11] + x[12] + x[15] == 360)
    m.Equation(22*x[16] - x[9] - x[11] - 22*x[17] == 0)
    m.Equation(22*x[17] - x[10] - x[12] - 22*x[18] == 0)
    m.Equation(20*x[19] - x[9] - 20*x[20] == 0)
    m.Equation(20*x[20] - x[10] - 20*x[21] == 0)
    m.Equation(7.5*x[22] - x[11] - 7.5*x[23] == 0)
    m.Equation(7.5*x[23] - x[12] - 7.5*x[24] == 0)
    m.Equation(x[16] == 440)
    m.Equation(x[21] == 349)
    m.Equation(x[24] == 320)
    m.Equation(x[16] - x[17] >= 0)
    m.Equation(x[17] - x[18] >= 0)
    m.Equation(x[19] - x[20] >= 0)
    m.Equation(x[20] - x[21] >= 0)
    m.Equation(x[22] - x[23] >= 0)
    m.Equation(x[23] - x[24] >= 0)
    m.Equation(22*x[18] - x[13] == 7700)
    m.Equation(-x[14] - 20*x[19] == -8600)
    m.Equation(-x[15] - 7.5*x[22] == -2760)
    m.Equation(x[9] - 1620*x[25] <= 0)
    m.Equation(x[10] - 1620*x[26] <= 0)
    m.Equation(x[11] - 360*x[27] <= 0)
    m.Equation(x[12] - 360*x[28] <= 0)
    m.Equation(x[13] - 1980*x[29] <= 0)
    m.Equation(x[14] - 1620*x[30] <= 0)
    m.Equation(x[15] - 360*x[31] <= 0)
    m.Equation(x[0] - x[16] + x[19] + 200*x[25] <= 200)
    m.Equation(x[1] - x[17] + x[20] + 200*x[26] <= 200)
    m.Equation(x[3] - x[16] + x[22] + 200*x[27] <= 200)
    m.Equation(x[4] - x[17] + x[23] + 200*x[28] <= 200)
    m.Equation(x[1] - x[17] + x[20] + 200*x[25] <= 200)
    m.Equation(x[2] - x[18] + x[21] + 200*x[26] <= 200)
    m.Equation(x[4] - x[17] + x[23] + 200*x[27] <= 200)
    m.Equation(x[5] - x[18] + x[24] + 200*x[28] <= 200)
    m.Equation(x[6] - x[18] + 200*x[29] <= -120)
    m.Equation(x[7] + x[19] + 200*x[30] <= 700)
    m.Equation(x[8] + x[22] + 200*x[31] <= 700)
    m.Minimize(6600*x[25] + 6600*x[26] + 6600*x[27] + 6600*x[28] + 6600*x[29] + 6600*x[30] + 6600*x[31]
        + 670*(x[9]/(0.5*(x[0]**2*x[1] + x[1]**2*x[0]))**0.333333333333333)**0.83
        + 670*(x[10]/(0.5*(x[1]**2*x[2] + x[2]**2*x[1]))**0.333333333333333)**0.83
        + 670*(0.5*x[11]/(0.5*(x[3]**2*x[4] + x[4]**2*x[3]))**0.333333333333333)**0.83
        + 670*(0.5*x[12]/(0.5*(x[4]**2*x[5] + x[5]**2*x[4]))**0.333333333333333)**0.83
        + 670*(0.666666666666667*x[13]/(1250*x[6]**2)**0.333333333333333)**0.83 + 20*x[13]
        + 670*(0.666666666666667*x[14]/(2450*x[7]**2)**0.333333333333333)**0.83 + 120*x[14]
        + 670*(0.4*x[15]/(8712*x[8]**2)**0.333333333333333)**0.83 + 120*x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
