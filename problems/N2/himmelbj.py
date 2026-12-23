"""himmelbj

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  chemical equilibrium problem by A.P. Jones. It has a nonlinear objective and linear constraints
Type:         NLP, minimize
Solver size:  45 variables (0 integer), 16 equations, 0 slacks
Model:        45 variables, 16 constraints (16 equalities), 114 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log
Reference:    -1910.34472357, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       himmelbj.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.1, lb=1e-12) for _ in range(45)]
    m.Equation(x[0] + x[4] + x[17] + x[31] + 2*x[32] + 3*x[33] + 4*x[34] == 0.652981)
    m.Equation(x[1] + x[5] + x[13] + x[14] + x[15] + x[18] + x[26] + x[27] + x[28] + x[42] + x[44] == 0.281941)
    m.Equation(x[2] + x[6] + x[19] == 3.705233)
    m.Equation(x[3] + x[7] + x[12] + x[14] - x[15] + x[20] + x[25] + x[27] - x[28] + x[35] - x[37] + x[38] - x[40]
        - x[42] - x[44] == 47.00022)
    m.Equation(x[3] + x[8] + x[12] + x[13] + x[14] + x[15] + x[21] + x[25] + x[26] + x[27] + x[28] == 47.02972)
    m.Equation(x[9] + x[22] == 0.08005)
    m.Equation(x[10] + x[23] == 0.08813)
    m.Equation(x[11] + x[24] == 0.04829)
    m.Equation(x[30] + x[31] + x[32] + x[33] + x[34] == 0.0022725)
    m.Equation(x[7] - x[8] - x[9] + x[10] + x[11] + x[13] - 2*x[15] - x[16] - 4*x[30] - 3*x[31] - 2*x[32] - x[33] == 0)
    m.Equation(x[35] - x[31] - 2*x[32] - 3*x[33] - 4*x[34] + x[36] + x[37] == 0)
    m.Equation(x[38] + x[39] + x[40] == 0)
    m.Equation(x[41] - 4*x[37] + x[42] == 0)
    m.Equation(x[43] - 4*x[40] + x[44] == 0)
    m.Equation(x[16] == 0.0155)
    m.Equation(x[29] == 0.0211275)
    t0 = m.Intermediate(2.5966*x[11] - 7.69*x[1] - 11.52*x[2] - 36.6*x[3] - 10.94*x[4] - 39.39*x[12] - 21.35*x[13]
        - 32.84*x[14] + 6.26*x[15] + 10.45*x[17] - 0.5*x[19] + 2.2435*x[23] - 39.39*x[25] - 21.49*x[26]
        - 32.84*x[27] + 6.12*x[28] - 1.9028*x[31] - 2.8889*x[32] - 3.3622*x[33] - 7.4854*x[34]
        - 15.639*x[35] + 21.81*x[37] - 16.79*x[38] + 18.9779*x[40] + 11.959*x[42] + 12.899*x[44]
        + x[0]*m.log(x[0]) + x[1]*m.log(x[1]) + x[2]*m.log(x[2]) + x[3]*m.log(x[3]) + x[4]*m.log(x[4])
        + x[5]*m.log(x[5]) + x[6]*m.log(x[6]) + x[7]*m.log(x[7]) + x[8]*m.log(x[8]) + x[9]*m.log(x[9])
        + x[10]*m.log(x[10]) + x[11]*m.log(x[11]) + x[12]*m.log(x[12]) + x[13]*m.log(x[13])
        + x[14]*m.log(x[14]) + x[15]*m.log(x[15]) + x[16]*m.log(x[16]) + x[17]*m.log(x[17])
        + x[18]*m.log(x[18]) + x[19]*m.log(x[19]) + x[20]*m.log(x[20]) + x[21]*m.log(x[21])
        + x[22]*m.log(x[22]) + x[23]*m.log(x[23]) + x[24]*m.log(x[24]) + x[25]*m.log(x[25])
        + x[26]*m.log(x[26]) + x[27]*m.log(x[27]) + x[28]*m.log(x[28]) + x[29]*m.log(x[29])
        + x[30]*m.log(x[30]) + x[31]*m.log(x[31]) + x[32]*m.log(x[32]) + x[33]*m.log(x[33])
        + x[34]*m.log(x[34]) + x[35]*m.log(x[35]) + x[36]*m.log(x[36]) + x[37]*m.log(x[37])
        + x[38]*m.log(x[38]) + x[39]*m.log(x[39]) + x[40]*m.log(x[40]) + x[41]*m.log(x[41])
        + x[42]*m.log(x[42]) + x[43]*m.log(x[43]) + x[44]*m.log(x[44])
        - x[0]*m.log(x[0] + x[1] + x[2] + x[3]) - x[1]*m.log(x[0] + x[1] + x[2] + x[3])
        - x[2]*m.log(x[0] + x[1] + x[2] + x[3]) - x[3]*m.log(x[0] + x[1] + x[2] + x[3])
        - x[4]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[5]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[6]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[7]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[8]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16]))
    t1 = m.Intermediate(-(x[9]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16]))
        - x[10]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[11]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[12]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[13]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[14]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[15]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[16]*m.log(x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16])
        - x[17]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[18]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[19]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[20]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[21]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[22]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[23]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[24]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[25]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[26]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[27]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[28]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[29]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[30]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[31]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[32]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[33]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[34]*m.log(x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29]
        + x[30] + x[31] + x[32] + x[33] + x[34])
        - x[35]*m.log(x[35] + x[36] + x[37]) - x[36]*m.log(x[35] + x[36] + x[37])
        - x[37]*m.log(x[35] + x[36] + x[37]) - x[38]*m.log(x[38] + x[39] + x[40])
        - x[39]*m.log(x[38] + x[39] + x[40]) - x[40]*m.log(x[38] + x[39] + x[40])
        - x[41]*m.log(x[41] + x[42]) - x[42]*m.log(x[41] + x[42]) - x[43]*m.log(x[43] + x[44])
        - x[44]*m.log(x[43] + x[44]))
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
