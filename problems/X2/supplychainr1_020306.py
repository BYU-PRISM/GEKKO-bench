"""supplychainr1_020306

Set:          X2, MINLPLib
Application:  Supply Chain Design with Stochastic Inventory Management
Type:         MINLP, minimize
Solver size:  171 variables (27 integer), 114 equations, 78 slacks
Model:        93 variables, 114 constraints (36 equalities), 375 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: sqrt
Reference:    437551.183, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       supplychainr1_020306.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1, lb=1, ub=14))
    x.append(m.Var(2, lb=2, ub=14))
    x.append(m.Var(1, lb=1, ub=14))
    x.append(m.Var(1, lb=1, ub=13))
    x.append(m.Var(1, lb=1, ub=14))
    x.append(m.Var(2, lb=2, ub=15))
    x.append(m.Var(0, lb=0, ub=40007.5009381706))
    x.append(m.Var(0, lb=0, ub=48009.0011258047))
    x.append(m.Var(0, lb=0, ub=44008.2510319877))
    x.append(m.Var(0, lb=0, ub=10))
    x.append(m.Var(0, lb=0, ub=12))
    x.append(m.Var(0, lb=0, ub=11))
    x += [m.Var(0, lb=0) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=12) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=11) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=12) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=11) for _ in range(6)]
    x += [m.Var(0, lb=0) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(27)]
    m.Equation(x[66] + x[69] - x[72] == 0)
    m.Equation(x[67] + x[70] - x[73] == 0)
    m.Equation(x[68] + x[71] - x[74] == 0)
    m.Equation(x[75] - x[72] <= 0)
    m.Equation(x[76] - x[72] <= 0)
    m.Equation(x[77] - x[72] <= 0)
    m.Equation(x[78] - x[72] <= 0)
    m.Equation(x[79] - x[72] <= 0)
    m.Equation(x[80] - x[72] <= 0)
    m.Equation(x[81] - x[73] <= 0)
    m.Equation(x[82] - x[73] <= 0)
    m.Equation(x[83] - x[73] <= 0)
    m.Equation(x[84] - x[73] <= 0)
    m.Equation(x[85] - x[73] <= 0)
    m.Equation(x[86] - x[73] <= 0)
    m.Equation(x[87] - x[74] <= 0)
    m.Equation(x[88] - x[74] <= 0)
    m.Equation(x[89] - x[74] <= 0)
    m.Equation(x[90] - x[74] <= 0)
    m.Equation(x[91] - x[74] <= 0)
    m.Equation(x[92] - x[74] <= 0)
    m.Equation(x[75] + x[81] + x[87] == 1)
    m.Equation(x[76] + x[82] + x[88] == 1)
    m.Equation(x[77] + x[83] + x[89] == 1)
    m.Equation(x[78] + x[84] + x[90] == 1)
    m.Equation(x[79] + x[85] + x[91] == 1)
    m.Equation(x[80] + x[86] + x[92] == 1)
    m.Equation(x[0] - x[21] - x[27] - x[33] - x[75] - 2*x[81] - x[87] >= 0)
    m.Equation(x[1] - x[22] - x[28] - x[34] - 2*x[76] - 2*x[82] - 2*x[88] >= 0)
    m.Equation(x[2] - x[23] - x[29] - x[35] - x[77] - x[83] - 3*x[89] >= 0)
    m.Equation(x[3] - x[24] - x[30] - x[36] - x[78] - x[84] - x[90] >= 0)
    m.Equation(x[4] - x[25] - x[31] - x[37] - 3*x[79] - 2*x[85] - x[91] >= 0)
    m.Equation(x[5] - x[26] - x[32] - x[38] - 2*x[80] - 3*x[86] - 2*x[92] >= 0)
    m.Equation(x[12] + x[15] + x[18] - 123.093836325*x[75] - 115.89821235*x[76] - 77.3643639*x[77]
        - 134.42704815*x[78] - 80.45752485*x[79] - 88.174578675*x[80] == 0)
    m.Equation(x[13] + x[16] + x[19] - 123.093836325*x[81] - 115.89821235*x[82] - 77.3643639*x[83]
        - 134.42704815*x[84] - 80.45752485*x[85] - 88.174578675*x[86] == 0)
    m.Equation(x[14] + x[17] + x[20] - 123.093836325*x[87] - 115.89821235*x[88] - 77.3643639*x[89]
        - 134.42704815*x[90] - 80.45752485*x[91] - 88.174578675*x[92] == 0)
    m.Equation(x[12] - 619.41556425*x[66] <= 0)
    m.Equation(x[13] - 619.41556425*x[67] <= 0)
    m.Equation(x[14] - 619.41556425*x[68] <= 0)
    m.Equation(x[15] - 619.41556425*x[69] <= 0)
    m.Equation(x[16] - 619.41556425*x[70] <= 0)
    m.Equation(x[17] - 619.41556425*x[71] <= 0)
    m.Equation(x[18] + 619.41556425*x[72] <= 619.41556425)
    m.Equation(x[19] + 619.41556425*x[73] <= 619.41556425)
    m.Equation(x[20] + 619.41556425*x[74] <= 619.41556425)
    m.Equation(x[21] - x[9] + x[39] == 0)
    m.Equation(x[22] - x[9] + x[40] == 0)
    m.Equation(x[23] - x[9] + x[41] == 0)
    m.Equation(x[24] - x[9] + x[42] == 0)
    m.Equation(x[25] - x[9] + x[43] == 0)
    m.Equation(x[26] - x[9] + x[44] == 0)
    m.Equation(x[27] - x[10] + x[45] == 0)
    m.Equation(x[28] - x[10] + x[46] == 0)
    m.Equation(x[29] - x[10] + x[47] == 0)
    m.Equation(x[30] - x[10] + x[48] == 0)
    m.Equation(x[31] - x[10] + x[49] == 0)
    m.Equation(x[32] - x[10] + x[50] == 0)
    m.Equation(x[33] - x[11] + x[51] == 0)
    m.Equation(x[34] - x[11] + x[52] == 0)
    m.Equation(x[35] - x[11] + x[53] == 0)
    m.Equation(x[36] - x[11] + x[54] == 0)
    m.Equation(x[37] - x[11] + x[55] == 0)
    m.Equation(x[38] - x[11] + x[56] == 0)
    m.Equation(x[21] - 10*x[75] <= 0)
    m.Equation(x[22] - 10*x[76] <= 0)
    m.Equation(x[23] - 10*x[77] <= 0)
    m.Equation(x[24] - 10*x[78] <= 0)
    m.Equation(x[25] - 10*x[79] <= 0)
    m.Equation(x[26] - 10*x[80] <= 0)
    m.Equation(x[27] - 12*x[81] <= 0)
    m.Equation(x[28] - 12*x[82] <= 0)
    m.Equation(x[29] - 12*x[83] <= 0)
    m.Equation(x[30] - 12*x[84] <= 0)
    m.Equation(x[31] - 12*x[85] <= 0)
    m.Equation(x[32] - 12*x[86] <= 0)
    m.Equation(x[33] - 11*x[87] <= 0)
    m.Equation(x[34] - 11*x[88] <= 0)
    m.Equation(x[35] - 11*x[89] <= 0)
    m.Equation(x[36] - 11*x[90] <= 0)
    m.Equation(x[37] - 11*x[91] <= 0)
    m.Equation(x[38] - 11*x[92] <= 0)
    m.Equation(x[39] + 10*x[75] <= 10)
    m.Equation(x[40] + 10*x[76] <= 10)
    m.Equation(x[41] + 10*x[77] <= 10)
    m.Equation(x[42] + 10*x[78] <= 10)
    m.Equation(x[43] + 10*x[79] <= 10)
    m.Equation(x[44] + 10*x[80] <= 10)
    m.Equation(x[45] + 12*x[81] <= 12)
    m.Equation(x[46] + 12*x[82] <= 12)
    m.Equation(x[47] + 12*x[83] <= 12)
    m.Equation(x[48] + 12*x[84] <= 12)
    m.Equation(x[49] + 12*x[85] <= 12)
    m.Equation(x[50] + 12*x[86] <= 12)
    m.Equation(x[51] + 11*x[87] <= 11)
    m.Equation(x[52] + 11*x[88] <= 11)
    m.Equation(x[53] + 11*x[89] <= 11)
    m.Equation(x[54] + 11*x[90] <= 11)
    m.Equation(x[55] + 11*x[91] <= 11)
    m.Equation(x[56] + 11*x[92] <= 11)
    m.Equation(x[57] + x[60] + x[63] - 690.72410962302*x[75] - 1407.02886656603*x[76] - 79.3201437228845*x[77]
        - 2.91401731263049*x[78] - 855.94622404089*x[79] - 964.816732551601*x[80] == 0)
    m.Equation(x[58] + x[61] + x[64] - 690.72410962302*x[81] - 1407.02886656603*x[82] - 79.3201437228845*x[83]
        - 2.91401731263049*x[84] - 855.94622404089*x[85] - 964.816732551601*x[86] == 0)
    m.Equation(x[59] + x[62] + x[65] - 690.72410962302*x[87] - 1407.02886656603*x[88] - 79.3201437228845*x[89]
        - 2.91401731263049*x[90] - 855.94622404089*x[91] - 964.816732551601*x[92] == 0)
    m.Equation(x[57] - 4000.75009381706*x[66] <= 0)
    m.Equation(x[58] - 4000.75009381706*x[67] <= 0)
    m.Equation(x[59] - 4000.75009381706*x[68] <= 0)
    m.Equation(x[60] - 4000.75009381706*x[69] <= 0)
    m.Equation(x[61] - 4000.75009381706*x[70] <= 0)
    m.Equation(x[62] - 4000.75009381706*x[71] <= 0)
    m.Equation(x[63] + 4000.75009381706*x[72] <= 4000.75009381706)
    m.Equation(x[64] + 4000.75009381706*x[73] <= 4000.75009381706)
    m.Equation(x[65] + 4000.75009381706*x[74] <= 4000.75009381706)
    m.Equation(x[6] + 690.72410962302*x[21] + 1407.02886656603*x[22] + 79.3201437228845*x[23] + 2.91401731263049*x[24]
        + 855.94622404089*x[25] + 964.816732551601*x[26] - 3*x[57] - 10*x[60] == 0)
    m.Equation(x[7] + 690.72410962302*x[27] + 1407.02886656603*x[28] + 79.3201437228845*x[29] + 2.91401731263049*x[30]
        + 855.94622404089*x[31] + 964.816732551601*x[32] - 6*x[58] - 12*x[61] == 0)
    m.Equation(x[8] + 690.72410962302*x[33] + 1407.02886656603*x[34] + 79.3201437228845*x[35] + 2.91401731263049*x[36]
        + 855.94622404089*x[37] + 964.816732551601*x[38] - 9*x[59] - 11*x[62] == 0)
    m.Minimize(98.8943913335*x[12] + 1266.710322673*x[13] + 576.31843179225*x[14] + 505.9367490175*x[15]
        + 2181.163873483*x[16] + 544.0949228475*x[17] + 151717.47132*x[72] + 158432.66708*x[73]
        + 155503.75356*x[74] + 17986.4749305945*x[75] + 16608.1293312542*x[76] + 12718.9428305151*x[77]
        + 31542.1682444641*x[78] + 27684.4467382033*x[79] + 21088.788254886*x[80] + 32968.2805196111*x[81]
        + 15382.4826683217*x[82] + 13024.4125650671*x[83] + 32589.6848153206*x[84]
        + 20134.3014301096*x[85] + 32223.2266900764*x[86] + 17748.5846986448*x[87]
        + 17549.9907064495*x[88] + 36772.5625416759*x[89] + 31609.4271891265*x[90]
        + 9416.32984942185*x[91] + 21045.6190121083*x[92] + 322.234552934*m.sqrt(x[6] + 1e-08)
        + 302.50169455058*m.sqrt(x[7] + 1e-08) + 228.02026850162*m.sqrt(x[8] + 1e-08)
        + 6050.05692401735*m.sqrt(x[0] + 1e-08) + 5835.32285968594*m.sqrt(x[1] + 1e-08)
        + 5989.86353513014*m.sqrt(x[2] + 1e-08) + 539.712349032506*m.sqrt(x[3] + 1e-08)
        + 16850.0288492985*m.sqrt(x[4] + 1e-08) + 8222.60184978362*m.sqrt(x[5] + 1e-08))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
