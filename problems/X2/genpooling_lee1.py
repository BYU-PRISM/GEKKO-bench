"""genpooling_lee1

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         MINLP, minimize
Solver size:  119 variables (9 integer), 82 equations, 70 slacks
Model:        49 variables, 82 constraints (12 equalities), 241 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -4640.082413, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       genpooling_lee1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=229))
    x.append(m.Var(0, lb=0, ub=173))
    x.append(m.Var(0, lb=0, ub=284))
    x.append(m.Var(0, lb=0, ub=229))
    x.append(m.Var(0, lb=0, ub=173))
    x.append(m.Var(0, lb=0, ub=284))
    x.append(m.Var(0, lb=0, ub=229))
    x.append(m.Var(0, lb=0, ub=173))
    x.append(m.Var(0, lb=0, ub=284))
    x.append(m.Var(0, lb=0, ub=229))
    x.append(m.Var(0, lb=0, ub=173))
    x.append(m.Var(0, lb=0, ub=284))
    x.append(m.Var(0.13, lb=0.13, ub=0.89))
    x.append(m.Var(0.11, lb=0.11, ub=0.87))
    x.append(m.Var(0.13, lb=0.13, ub=0.89))
    x.append(m.Var(0.11, lb=0.11, ub=0.87))
    x.append(m.Var(0.13, lb=0.13, ub=0.89))
    x.append(m.Var(0.11, lb=0.11, ub=0.87))
    x.append(m.Var(0.13, lb=0.13, ub=0.89))
    x.append(m.Var(0.11, lb=0.11, ub=0.87))
    x += [m.Var(0, lb=0, ub=686) for _ in range(20)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    m.Equation(0.13*x[20] + 0.89*x[24] + 0.69*x[28] + 0.28*x[32] + 0.35*x[36] - x[12]*x[0] - x[12]*x[1] - x[12]*x[2] == 0)
    m.Equation(0.87*x[20] + 0.11*x[24] + 0.31*x[28] + 0.72*x[32] + 0.65*x[36] - x[13]*x[0] - x[13]*x[1] - x[13]*x[2] == 0)
    m.Equation(0.13*x[21] + 0.89*x[25] + 0.69*x[29] + 0.28*x[33] + 0.35*x[37] - x[14]*x[3] - x[14]*x[4] - x[14]*x[5] == 0)
    m.Equation(0.87*x[21] + 0.11*x[25] + 0.31*x[29] + 0.72*x[33] + 0.65*x[37] - x[15]*x[3] - x[15]*x[4] - x[15]*x[5] == 0)
    m.Equation(0.13*x[22] + 0.89*x[26] + 0.69*x[30] + 0.28*x[34] + 0.35*x[38] - x[16]*x[6] - x[16]*x[7] - x[16]*x[8] == 0)
    m.Equation(0.87*x[22] + 0.11*x[26] + 0.31*x[30] + 0.72*x[34] + 0.65*x[38] - x[17]*x[6] - x[17]*x[7] - x[17]*x[8] == 0)
    m.Equation(0.13*x[23] + 0.89*x[27] + 0.69*x[31] + 0.28*x[35] + 0.35*x[39] - x[18]*x[9] - x[18]*x[10] - x[18]*x[11] == 0)
    m.Equation(0.87*x[23] + 0.11*x[27] + 0.31*x[31] + 0.72*x[35] + 0.65*x[39] - x[19]*x[9] - x[19]*x[10] - x[19]*x[11] == 0)
    m.Equation(0.56*x[0] - x[12]*x[0] - x[14]*x[3] - x[16]*x[6] - x[18]*x[9] + 0.56*x[3] + 0.56*x[6] + 0.56*x[9] <= 0)
    m.Equation(0.44*x[0] - x[13]*x[0] - x[15]*x[3] - x[17]*x[6] - x[19]*x[9] + 0.44*x[3] + 0.44*x[6] + 0.44*x[9] <= 0)
    m.Equation(0.3*x[1] - x[12]*x[1] - x[14]*x[4] - x[16]*x[7] - x[18]*x[10] + 0.3*x[4] + 0.3*x[7] + 0.3*x[10] <= 0)
    m.Equation(0.7*x[1] - x[13]*x[1] - x[15]*x[4] - x[17]*x[7] - x[19]*x[10] + 0.7*x[4] + 0.7*x[7] + 0.7*x[10] <= 0)
    m.Equation(0.41*x[2] - x[12]*x[2] - x[14]*x[5] - x[16]*x[8] - x[18]*x[11] + 0.41*x[5] + 0.41*x[8] + 0.41*x[11] <= 0)
    m.Equation(0.59*x[2] - x[13]*x[2] - x[15]*x[5] - x[17]*x[8] - x[19]*x[11] + 0.59*x[5] + 0.59*x[8] + 0.59*x[11] <= 0)
    m.Equation(x[12]*x[0] + x[14]*x[3] + x[16]*x[6] + x[18]*x[9] - 0.56*x[0] - 0.56*x[3] - 0.56*x[6] - 0.56*x[9] <= 0)
    m.Equation(x[13]*x[0] + x[15]*x[3] + x[17]*x[6] + x[19]*x[9] - 0.44*x[0] - 0.44*x[3] - 0.44*x[6] - 0.44*x[9] <= 0)
    m.Equation(x[12]*x[1] + x[14]*x[4] + x[16]*x[7] + x[18]*x[10] - 0.3*x[1] - 0.3*x[4] - 0.3*x[7] - 0.3*x[10] <= 0)
    m.Equation(x[13]*x[1] + x[15]*x[4] + x[17]*x[7] + x[19]*x[10] - 0.7*x[1] - 0.7*x[4] - 0.7*x[7] - 0.7*x[10] <= 0)
    m.Equation(x[12]*x[2] + x[14]*x[5] + x[16]*x[8] + x[18]*x[11] - 0.41*x[2] - 0.41*x[5] - 0.41*x[8] - 0.41*x[11] <= 0)
    m.Equation(x[13]*x[2] + x[15]*x[5] + x[17]*x[8] + x[19]*x[11] - 0.59*x[2] - 0.59*x[5] - 0.59*x[8] - 0.59*x[11] <= 0)
    m.Equation(-x[0] - x[3] - x[6] - x[9] <= -229)
    m.Equation(-x[1] - x[4] - x[7] - x[10] <= -173)
    m.Equation(-x[2] - x[5] - x[8] - x[11] <= -284)
    m.Equation(x[0] + x[3] + x[6] + x[9] <= 229)
    m.Equation(x[1] + x[4] + x[7] + x[10] <= 173)
    m.Equation(x[2] + x[5] + x[8] + x[11] <= 284)
    m.Equation(x[20] - x[0] - x[1] - x[2] + x[24] + x[28] + x[32] + x[36] == 0)
    m.Equation(x[21] - x[3] - x[4] - x[5] + x[25] + x[29] + x[33] + x[37] == 0)
    m.Equation(x[22] - x[6] - x[7] - x[8] + x[26] + x[30] + x[34] + x[38] == 0)
    m.Equation(x[23] - x[9] - x[10] - x[11] + x[27] + x[31] + x[35] + x[39] == 0)
    m.Equation(x[20] - 686*x[45] <= 0)
    m.Equation(x[21] - 686*x[46] <= 0)
    m.Equation(x[22] - 686*x[47] <= 0)
    m.Equation(x[23] - 686*x[48] <= 0)
    m.Equation(x[24] - 686*x[45] <= 0)
    m.Equation(x[25] - 686*x[46] <= 0)
    m.Equation(x[26] - 686*x[47] <= 0)
    m.Equation(x[27] - 686*x[48] <= 0)
    m.Equation(x[28] - 686*x[45] <= 0)
    m.Equation(x[29] - 686*x[46] <= 0)
    m.Equation(x[30] - 686*x[47] <= 0)
    m.Equation(x[31] - 686*x[48] <= 0)
    m.Equation(x[32] - 686*x[45] <= 0)
    m.Equation(x[33] - 686*x[46] <= 0)
    m.Equation(x[34] - 686*x[47] <= 0)
    m.Equation(x[35] - 686*x[48] <= 0)
    m.Equation(x[36] - 686*x[45] <= 0)
    m.Equation(x[37] - 686*x[46] <= 0)
    m.Equation(x[38] - 686*x[47] <= 0)
    m.Equation(x[39] - 686*x[48] <= 0)
    m.Equation(x[20] - 686*x[40] <= 0)
    m.Equation(x[21] - 686*x[40] <= 0)
    m.Equation(x[22] - 686*x[40] <= 0)
    m.Equation(x[23] - 686*x[40] <= 0)
    m.Equation(x[24] - 686*x[41] <= 0)
    m.Equation(x[25] - 686*x[41] <= 0)
    m.Equation(x[26] - 686*x[41] <= 0)
    m.Equation(x[27] - 686*x[41] <= 0)
    m.Equation(x[28] - 686*x[42] <= 0)
    m.Equation(x[29] - 686*x[42] <= 0)
    m.Equation(x[30] - 686*x[42] <= 0)
    m.Equation(x[31] - 686*x[42] <= 0)
    m.Equation(x[32] - 686*x[43] <= 0)
    m.Equation(x[33] - 686*x[43] <= 0)
    m.Equation(x[34] - 686*x[43] <= 0)
    m.Equation(x[35] - 686*x[43] <= 0)
    m.Equation(x[36] - 686*x[44] <= 0)
    m.Equation(x[37] - 686*x[44] <= 0)
    m.Equation(x[38] - 686*x[44] <= 0)
    m.Equation(x[39] - 686*x[44] <= 0)
    m.Equation(x[0] - 229*x[45] <= 0)
    m.Equation(x[1] - 173*x[45] <= 0)
    m.Equation(x[2] - 284*x[45] <= 0)
    m.Equation(x[3] - 229*x[46] <= 0)
    m.Equation(x[4] - 173*x[46] <= 0)
    m.Equation(x[5] - 284*x[46] <= 0)
    m.Equation(x[6] - 229*x[47] <= 0)
    m.Equation(x[7] - 173*x[47] <= 0)
    m.Equation(x[8] - 284*x[47] <= 0)
    m.Equation(x[9] - 229*x[48] <= 0)
    m.Equation(x[10] - 173*x[48] <= 0)
    m.Equation(x[11] - 284*x[48] <= 0)
    m.Minimize(6.2*x[20] - 10.5*x[0] - 11.2*x[1] - 12.5*x[2] - 10.5*x[3] - 11.2*x[4] - 12.5*x[5] - 10.5*x[6]
        - 11.2*x[7] - 12.5*x[8] - 10.5*x[9] - 11.2*x[10] - 12.5*x[11] + 9.4*x[21] + 7.6*x[22] + 10.2*x[23]
        + 1.67*x[24] + 2.53*x[25] + 2.05*x[26] + 2.75*x[27] + 3.58*x[28] + 5.42*x[29] + 4.39*x[30]
        + 5.89*x[31] + 4.53*x[32] + 6.87*x[33] + 5.55*x[34] + 7.45*x[35] + 2.62*x[36] + 3.98*x[37]
        + 3.22*x[38] + 4.32*x[39] + 260*x[40] + 70*x[41] + 150*x[42] + 190*x[43] + 110*x[44] + 310*x[45]
        + 470*x[46] + 380*x[47] + 510*x[48])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
