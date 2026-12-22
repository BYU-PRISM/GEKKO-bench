"""genpooling_lee2

Set:          X2, MINLPLib
Application:  Pooling problem
Type:         MINLP, minimize
Solver size:  129 variables (9 integer), 92 equations, 76 slacks
Model:        53 variables, 92 constraints (16 equalities), 261 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -3849.265424, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       genpooling_lee2.nl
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
    x.append(m.Var(0.0909, lb=0.0909, ub=0.5))
    x.append(m.Var(0.125, lb=0.125, ub=0.5455))
    x.append(m.Var(0.1428, lb=0.1428, ub=0.5195))
    x.append(m.Var(0.0909, lb=0.0909, ub=0.5))
    x.append(m.Var(0.125, lb=0.125, ub=0.5455))
    x.append(m.Var(0.1428, lb=0.1428, ub=0.5195))
    x.append(m.Var(0.0909, lb=0.0909, ub=0.5))
    x.append(m.Var(0.125, lb=0.125, ub=0.5455))
    x.append(m.Var(0.1428, lb=0.1428, ub=0.5195))
    x.append(m.Var(0.0909, lb=0.0909, ub=0.5))
    x.append(m.Var(0.125, lb=0.125, ub=0.5455))
    x.append(m.Var(0.1428, lb=0.1428, ub=0.5195))
    x += [m.Var(0, lb=0, ub=686) for _ in range(20)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    m.Equation(0.0909*x[24] + 0.5*x[28] + 0.32*x[32] + 0.4286*x[36] + 0.1299*x[40] - x[12]*x[0] - x[12]*x[1]
        - x[12]*x[2] == 0)
    m.Equation(0.5455*x[24] + 0.125*x[28] + 0.44*x[32] + 0.4286*x[36] + 0.3506*x[40] - x[13]*x[0] - x[13]*x[1]
        - x[13]*x[2] == 0)
    m.Equation(0.3636*x[24] + 0.375*x[28] + 0.24*x[32] + 0.1428*x[36] + 0.5195*x[40] - x[14]*x[0] - x[14]*x[1]
        - x[14]*x[2] == 0)
    m.Equation(0.0909*x[25] + 0.5*x[29] + 0.32*x[33] + 0.4286*x[37] + 0.1299*x[41] - x[15]*x[3] - x[15]*x[4]
        - x[15]*x[5] == 0)
    m.Equation(0.5455*x[25] + 0.125*x[29] + 0.44*x[33] + 0.4286*x[37] + 0.3506*x[41] - x[16]*x[3] - x[16]*x[4]
        - x[16]*x[5] == 0)
    m.Equation(0.3636*x[25] + 0.375*x[29] + 0.24*x[33] + 0.1428*x[37] + 0.5195*x[41] - x[17]*x[3] - x[17]*x[4]
        - x[17]*x[5] == 0)
    m.Equation(0.0909*x[26] + 0.5*x[30] + 0.32*x[34] + 0.4286*x[38] + 0.1299*x[42] - x[18]*x[6] - x[18]*x[7]
        - x[18]*x[8] == 0)
    m.Equation(0.5455*x[26] + 0.125*x[30] + 0.44*x[34] + 0.4286*x[38] + 0.3506*x[42] - x[19]*x[6] - x[19]*x[7]
        - x[19]*x[8] == 0)
    m.Equation(0.3636*x[26] + 0.375*x[30] + 0.24*x[34] + 0.1428*x[38] + 0.5195*x[42] - x[20]*x[6] - x[20]*x[7]
        - x[20]*x[8] == 0)
    m.Equation(0.0909*x[27] + 0.5*x[31] + 0.32*x[35] + 0.4286*x[39] + 0.1299*x[43] - x[21]*x[9] - x[21]*x[10]
        - x[21]*x[11] == 0)
    m.Equation(0.5455*x[27] + 0.125*x[31] + 0.44*x[35] + 0.4286*x[39] + 0.3506*x[43] - x[22]*x[9] - x[22]*x[10]
        - x[22]*x[11] == 0)
    m.Equation(0.3636*x[27] + 0.375*x[31] + 0.24*x[35] + 0.1428*x[39] + 0.5195*x[43] - x[23]*x[9] - x[23]*x[10]
        - x[23]*x[11] == 0)
    m.Equation(0.13*x[0] - x[12]*x[0] - x[15]*x[3] - x[18]*x[6] - x[21]*x[9] + 0.13*x[3] + 0.13*x[6] + 0.13*x[9] <= 0)
    m.Equation(0.38*x[0] - x[13]*x[0] - x[16]*x[3] - x[19]*x[6] - x[22]*x[9] + 0.38*x[3] + 0.38*x[6] + 0.38*x[9] <= 0)
    m.Equation(0.49*x[0] - x[14]*x[0] - x[17]*x[3] - x[20]*x[6] - x[23]*x[9] + 0.49*x[3] + 0.49*x[6] + 0.49*x[9] <= 0)
    m.Equation(0.27*x[1] - x[12]*x[1] - x[15]*x[4] - x[18]*x[7] - x[21]*x[10] + 0.27*x[4] + 0.27*x[7] + 0.27*x[10] <= 0)
    m.Equation(0.43*x[1] - x[13]*x[1] - x[16]*x[4] - x[19]*x[7] - x[22]*x[10] + 0.43*x[4] + 0.43*x[7] + 0.43*x[10] <= 0)
    m.Equation(0.3*x[1] - x[14]*x[1] - x[17]*x[4] - x[20]*x[7] - x[23]*x[10] + 0.3*x[4] + 0.3*x[7] + 0.3*x[10] <= 0)
    m.Equation(0.45*x[2] - x[12]*x[2] - x[15]*x[5] - x[18]*x[8] - x[21]*x[11] + 0.45*x[5] + 0.45*x[8] + 0.45*x[11] <= 0)
    m.Equation(0.2*x[2] - x[13]*x[2] - x[16]*x[5] - x[19]*x[8] - x[22]*x[11] + 0.2*x[5] + 0.2*x[8] + 0.2*x[11] <= 0)
    m.Equation(0.35*x[2] - x[14]*x[2] - x[17]*x[5] - x[20]*x[8] - x[23]*x[11] + 0.35*x[5] + 0.35*x[8] + 0.35*x[11] <= 0)
    m.Equation(x[12]*x[0] + x[15]*x[3] + x[18]*x[6] + x[21]*x[9] - 0.13*x[0] - 0.13*x[3] - 0.13*x[6] - 0.13*x[9] <= 0)
    m.Equation(x[13]*x[0] + x[16]*x[3] + x[19]*x[6] + x[22]*x[9] - 0.38*x[0] - 0.38*x[3] - 0.38*x[6] - 0.38*x[9] <= 0)
    m.Equation(x[14]*x[0] + x[17]*x[3] + x[20]*x[6] + x[23]*x[9] - 0.49*x[0] - 0.49*x[3] - 0.49*x[6] - 0.49*x[9] <= 0)
    m.Equation(x[12]*x[1] + x[15]*x[4] + x[18]*x[7] + x[21]*x[10] - 0.27*x[1] - 0.27*x[4] - 0.27*x[7] - 0.27*x[10] <= 0)
    m.Equation(x[13]*x[1] + x[16]*x[4] + x[19]*x[7] + x[22]*x[10] - 0.43*x[1] - 0.43*x[4] - 0.43*x[7] - 0.43*x[10] <= 0)
    m.Equation(x[14]*x[1] + x[17]*x[4] + x[20]*x[7] + x[23]*x[10] - 0.3*x[1] - 0.3*x[4] - 0.3*x[7] - 0.3*x[10] <= 0)
    m.Equation(x[12]*x[2] + x[15]*x[5] + x[18]*x[8] + x[21]*x[11] - 0.45*x[2] - 0.45*x[5] - 0.45*x[8] - 0.45*x[11] <= 0)
    m.Equation(x[13]*x[2] + x[16]*x[5] + x[19]*x[8] + x[22]*x[11] - 0.2*x[2] - 0.2*x[5] - 0.2*x[8] - 0.2*x[11] <= 0)
    m.Equation(x[14]*x[2] + x[17]*x[5] + x[20]*x[8] + x[23]*x[11] - 0.35*x[2] - 0.35*x[5] - 0.35*x[8] - 0.35*x[11] <= 0)
    m.Equation(-x[0] - x[3] - x[6] - x[9] <= -229)
    m.Equation(-x[1] - x[4] - x[7] - x[10] <= -173)
    m.Equation(-x[2] - x[5] - x[8] - x[11] <= -284)
    m.Equation(x[0] + x[3] + x[6] + x[9] <= 229)
    m.Equation(x[1] + x[4] + x[7] + x[10] <= 173)
    m.Equation(x[2] + x[5] + x[8] + x[11] <= 284)
    m.Equation(x[24] - x[0] - x[1] - x[2] + x[28] + x[32] + x[36] + x[40] == 0)
    m.Equation(x[25] - x[3] - x[4] - x[5] + x[29] + x[33] + x[37] + x[41] == 0)
    m.Equation(x[26] - x[6] - x[7] - x[8] + x[30] + x[34] + x[38] + x[42] == 0)
    m.Equation(x[27] - x[9] - x[10] - x[11] + x[31] + x[35] + x[39] + x[43] == 0)
    m.Equation(x[24] - 686*x[49] <= 0)
    m.Equation(x[25] - 686*x[50] <= 0)
    m.Equation(x[26] - 686*x[51] <= 0)
    m.Equation(x[27] - 686*x[52] <= 0)
    m.Equation(x[28] - 686*x[49] <= 0)
    m.Equation(x[29] - 686*x[50] <= 0)
    m.Equation(x[30] - 686*x[51] <= 0)
    m.Equation(x[31] - 686*x[52] <= 0)
    m.Equation(x[32] - 686*x[49] <= 0)
    m.Equation(x[33] - 686*x[50] <= 0)
    m.Equation(x[34] - 686*x[51] <= 0)
    m.Equation(x[35] - 686*x[52] <= 0)
    m.Equation(x[36] - 686*x[49] <= 0)
    m.Equation(x[37] - 686*x[50] <= 0)
    m.Equation(x[38] - 686*x[51] <= 0)
    m.Equation(x[39] - 686*x[52] <= 0)
    m.Equation(x[40] - 686*x[49] <= 0)
    m.Equation(x[41] - 686*x[50] <= 0)
    m.Equation(x[42] - 686*x[51] <= 0)
    m.Equation(x[43] - 686*x[52] <= 0)
    m.Equation(x[24] - 686*x[44] <= 0)
    m.Equation(x[25] - 686*x[44] <= 0)
    m.Equation(x[26] - 686*x[44] <= 0)
    m.Equation(x[27] - 686*x[44] <= 0)
    m.Equation(x[28] - 686*x[45] <= 0)
    m.Equation(x[29] - 686*x[45] <= 0)
    m.Equation(x[30] - 686*x[45] <= 0)
    m.Equation(x[31] - 686*x[45] <= 0)
    m.Equation(x[32] - 686*x[46] <= 0)
    m.Equation(x[33] - 686*x[46] <= 0)
    m.Equation(x[34] - 686*x[46] <= 0)
    m.Equation(x[35] - 686*x[46] <= 0)
    m.Equation(x[36] - 686*x[47] <= 0)
    m.Equation(x[37] - 686*x[47] <= 0)
    m.Equation(x[38] - 686*x[47] <= 0)
    m.Equation(x[39] - 686*x[47] <= 0)
    m.Equation(x[40] - 686*x[48] <= 0)
    m.Equation(x[41] - 686*x[48] <= 0)
    m.Equation(x[42] - 686*x[48] <= 0)
    m.Equation(x[43] - 686*x[48] <= 0)
    m.Equation(x[0] - 229*x[49] <= 0)
    m.Equation(x[1] - 173*x[49] <= 0)
    m.Equation(x[2] - 284*x[49] <= 0)
    m.Equation(x[3] - 229*x[50] <= 0)
    m.Equation(x[4] - 173*x[50] <= 0)
    m.Equation(x[5] - 284*x[50] <= 0)
    m.Equation(x[6] - 229*x[51] <= 0)
    m.Equation(x[7] - 173*x[51] <= 0)
    m.Equation(x[8] - 284*x[51] <= 0)
    m.Equation(x[9] - 229*x[52] <= 0)
    m.Equation(x[10] - 173*x[52] <= 0)
    m.Equation(x[11] - 284*x[52] <= 0)
    m.Minimize(6.2*x[24] - 10.5*x[0] - 11.2*x[1] - 12.5*x[2] - 10.5*x[3] - 11.2*x[4] - 12.5*x[5] - 10.5*x[6]
        - 11.2*x[7] - 12.5*x[8] - 10.5*x[9] - 11.2*x[10] - 12.5*x[11] + 9.4*x[25] + 7.6*x[26] + 10.2*x[27]
        + 1.67*x[28] + 2.53*x[29] + 2.05*x[30] + 2.75*x[31] + 3.58*x[32] + 5.42*x[33] + 4.39*x[34]
        + 5.89*x[35] + 4.53*x[36] + 6.87*x[37] + 5.55*x[38] + 7.45*x[39] + 2.62*x[40] + 3.98*x[41]
        + 3.22*x[42] + 4.32*x[43] + 260*x[44] + 70*x[45] + 150*x[46] + 190*x[47] + 110*x[48] + 310*x[49]
        + 470*x[50] + 380*x[51] + 510*x[52])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
