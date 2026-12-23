"""pool_m_42006

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  157 variables (42 integer), 76 equations, 67 slacks
Model:        90 variables, 76 constraints (9 equalities), 353 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1369.84536812, best known (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       pool_m_42006.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=59.393))
    x.append(m.Var(0, lb=0, ub=30.038))
    x.append(m.Var(0, lb=0, ub=50.347))
    x.append(m.Var(0, lb=0, ub=28.229))
    x.append(m.Var(0, lb=0, ub=129.848))
    x.append(m.Var(0, lb=0, ub=22.817))
    x.append(m.Var(0, lb=0, ub=27.288))
    x.append(m.Var(0, lb=0, ub=16.486))
    x.append(m.Var(0, lb=0, ub=39.8))
    x.append(m.Var(0, lb=0, ub=24.579))
    x.append(m.Var(0, lb=0, ub=28.004))
    x.append(m.Var(0, lb=0, ub=92.32))
    x.append(m.Var(0, lb=0, ub=24.756))
    x.append(m.Var(0, lb=0, ub=22.586))
    x.append(m.Var(1.9425000000000001, lb=0.548, ub=3.337))
    x.append(m.Var(2.8975, lb=1.18, ub=4.615))
    x.append(m.Var(1.9425000000000001, lb=0.548, ub=3.337))
    x.append(m.Var(2.8975, lb=1.18, ub=4.615))
    x.append(m.Var(1.9425000000000001, lb=0.548, ub=3.337))
    x.append(m.Var(2.8975, lb=1.18, ub=4.615))
    x.append(m.Var(0, lb=0, ub=27.212))
    x.append(m.Var(0, lb=0, ub=48.643))
    x.append(m.Var(0, lb=0, ub=36.626))
    x.append(m.Var(0, lb=0, ub=25.572))
    x.append(m.Var(0, lb=0, ub=36.398))
    x.append(m.Var(0, lb=0, ub=31.338))
    x.append(m.Var(0, lb=0, ub=37.138))
    x.append(m.Var(0, lb=0, ub=33.837))
    x.append(m.Var(0, lb=0, ub=31.892))
    x.append(m.Var(0, lb=0, ub=32.091))
    x.append(m.Var(0, lb=0, ub=38.452))
    x.append(m.Var(0, lb=0, ub=33.865))
    x.append(m.Var(0, lb=0, ub=19.079))
    x.append(m.Var(0, lb=0, ub=34.66))
    x.append(m.Var(0, lb=0, ub=21.668))
    x.append(m.Var(0, lb=0, ub=27.437))
    x.append(m.Var(0, lb=0, ub=29.372))
    x.append(m.Var(0, lb=0, ub=38.56))
    x.append(m.Var(0, lb=0, ub=27.983))
    x.append(m.Var(0, lb=0, ub=32.455))
    x.append(m.Var(0, lb=0, ub=29.218))
    x.append(m.Var(0, lb=0, ub=33.265))
    x.append(m.Var(0, lb=0, ub=23.774))
    x.append(m.Var(0, lb=0, ub=36.723))
    x.append(m.Var(0, lb=0, ub=19.978))
    x.append(m.Var(0, lb=0, ub=19.968))
    x.append(m.Var(0, lb=0, ub=34.616))
    x.append(m.Var(0, lb=0, ub=15.571))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(42)]
    m.Equation(1.802*x[20] + 2.143*x[22] + 0.548*x[25] + 3.337*x[28] + 0.73*x[31] + 0.692*x[32] + 1.668*x[34]
        - x[14]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(2.065*x[20] + 2.674*x[22] + 3.624*x[25] + 3.842*x[28] + 1.18*x[31] + 4.615*x[32] + 2.878*x[34]
        - x[15]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(1.802*x[21] + 2.143*x[23] + 0.548*x[26] + 3.337*x[29] + 1.668*x[35]
        - x[16]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(2.065*x[21] + 2.674*x[23] + 3.624*x[26] + 3.842*x[29] + 2.878*x[35]
        - x[17]*(x[4] + x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(2.143*x[24] + 0.548*x[27] + 3.337*x[30] + 0.692*x[33] + 1.668*x[36]
        - x[18]*(x[9] + x[10] + x[11] + x[12] + x[13]) == 0)
    m.Equation(2.674*x[24] + 3.624*x[27] + 3.842*x[30] + 4.615*x[33] + 2.878*x[36]
        - x[19]*(x[9] + x[10] + x[11] + x[12] + x[13]) == 0)
    m.Equation(0.3809999999999998*x[37] - 1.762*x[0] - 1.762*x[4] - 1.762*x[9] - 1.032*x[43] + x[14]*x[0] + x[16]*x[4]
        + x[18]*x[9] <= 0)
    m.Equation(x[15]*x[0] - 3.069*x[0] - 3.069*x[4] - 3.069*x[9] - 0.395*x[37] - 1.889*x[43] + x[17]*x[4] + x[19]*x[9] <= 0)
    m.Equation(x[14]*x[1] - 3.918*x[1] - 3.918*x[5] - 3.918*x[10] - 1.7750000000000004*x[38] - 3.188*x[44]
        + x[16]*x[5] + x[18]*x[10] <= 0)
    m.Equation(0.8049999999999999*x[38] - 1.869*x[1] - 1.869*x[5] - 1.869*x[10] - 0.6890000000000001*x[44]
        + x[15]*x[1] + x[17]*x[5] + x[19]*x[10] <= 0)
    m.Equation(x[16]*x[6] - 1.878*x[6] - 1.878*x[11] - 1.3299999999999998*x[41] - 1.186*x[45] + x[18]*x[11] <= 0)
    m.Equation(0.6059999999999999*x[45] - 4.009*x[6] - 4.009*x[11] - 0.38500000000000023*x[41] + x[17]*x[6]
        + x[19]*x[11] <= 0)
    m.Equation(0.8159999999999998*x[39] - 1.327*x[2] - 1.327*x[7] - 1.327*x[12] - 0.635*x[46] + x[14]*x[2]
        + x[16]*x[7] + x[18]*x[12] <= 0)
    m.Equation(0.895*x[46] - 3.72*x[2] - 3.72*x[7] - 3.72*x[12] - 1.0460000000000003*x[39] + x[15]*x[2] + x[17]*x[7]
        + x[19]*x[12] <= 0)
    m.Equation(0.8469999999999998*x[40] - 1.296*x[3] - 1.296*x[8] - 1.296*x[13] - 0.748*x[42]
        - 0.6040000000000001*x[47] + x[14]*x[3] + x[16]*x[8] + x[18]*x[13] <= 0)
    m.Equation(0.04899999999999993*x[42] - 3.575*x[3] - 3.575*x[8] - 3.575*x[13] - 0.9010000000000002*x[40]
        + 1.04*x[47] + x[15]*x[3] + x[17]*x[8] + x[19]*x[13] <= 0)
    m.Equation(x[20] - 27.212*x[48] <= 0)
    m.Equation(x[21] - 48.643*x[49] <= 0)
    m.Equation(x[22] - 36.626*x[50] <= 0)
    m.Equation(x[23] - 25.572*x[51] <= 0)
    m.Equation(x[24] - 36.398*x[52] <= 0)
    m.Equation(x[25] - 31.338*x[53] <= 0)
    m.Equation(x[26] - 37.138*x[54] <= 0)
    m.Equation(x[27] - 33.837*x[55] <= 0)
    m.Equation(x[28] - 31.892*x[56] <= 0)
    m.Equation(x[29] - 32.091*x[57] <= 0)
    m.Equation(x[30] - 38.452*x[58] <= 0)
    m.Equation(x[31] - 33.865*x[59] <= 0)
    m.Equation(x[32] - 19.079*x[60] <= 0)
    m.Equation(x[33] - 34.66*x[61] <= 0)
    m.Equation(x[34] - 21.668*x[62] <= 0)
    m.Equation(x[35] - 27.437*x[63] <= 0)
    m.Equation(x[36] - 29.372*x[64] <= 0)
    m.Equation(x[0] - 59.393*x[65] <= 0)
    m.Equation(x[1] - 30.038*x[66] <= 0)
    m.Equation(x[2] - 50.347*x[67] <= 0)
    m.Equation(x[3] - 28.229*x[68] <= 0)
    m.Equation(x[4] - 129.848*x[69] <= 0)
    m.Equation(x[5] - 22.817*x[70] <= 0)
    m.Equation(x[6] - 27.288*x[71] <= 0)
    m.Equation(x[7] - 16.486*x[72] <= 0)
    m.Equation(x[8] - 39.8*x[73] <= 0)
    m.Equation(x[9] - 24.579*x[74] <= 0)
    m.Equation(x[10] - 28.004*x[75] <= 0)
    m.Equation(x[11] - 92.32*x[76] <= 0)
    m.Equation(x[12] - 24.756*x[77] <= 0)
    m.Equation(x[13] - 22.586*x[78] <= 0)
    m.Equation(x[37] - 38.56*x[79] <= 0)
    m.Equation(x[38] - 27.983*x[80] <= 0)
    m.Equation(x[39] - 32.455*x[81] <= 0)
    m.Equation(x[40] - 29.218*x[82] <= 0)
    m.Equation(x[41] - 33.265*x[83] <= 0)
    m.Equation(x[42] - 23.774*x[84] <= 0)
    m.Equation(x[43] - 36.723*x[85] <= 0)
    m.Equation(x[44] - 19.978*x[86] <= 0)
    m.Equation(x[45] - 19.968*x[87] <= 0)
    m.Equation(x[46] - 34.616*x[88] <= 0)
    m.Equation(x[47] - 15.571*x[89] <= 0)
    m.Equation(x[20] + x[21] <= 54.603)
    m.Equation(x[22] + x[23] + x[24] + x[37] + x[38] + x[39] + x[40] <= 51.333)
    m.Equation(x[25] + x[26] + x[27] + x[41] + x[42] <= 28.901)
    m.Equation(x[28] + x[29] + x[30] <= 42.521)
    m.Equation(x[31] + x[43] + x[44] <= 27.818)
    m.Equation(x[32] + x[33] + x[45] + x[46] + x[47] <= 80.814)
    m.Equation(x[34] + x[35] + x[36] <= 54.503)
    m.Equation(x[0] + x[4] + x[9] + x[37] + x[43] <= 154.583)
    m.Equation(x[1] + x[5] + x[10] + x[38] + x[44] <= 10.001)
    m.Equation(x[6] + x[11] + x[41] + x[45] <= 99.309)
    m.Equation(x[2] + x[7] + x[12] + x[39] + x[46] <= 52.814)
    m.Equation(x[3] + x[8] + x[13] + x[40] + x[42] + x[47] <= 23.23)
    m.Equation(x[20] - x[0] - x[1] - x[2] - x[3] + x[22] + x[25] + x[28] + x[31] + x[32] + x[34] == 0)
    m.Equation(x[21] - x[4] - x[5] - x[6] - x[7] - x[8] + x[23] + x[26] + x[29] + x[35] == 0)
    m.Equation(x[24] - x[9] - x[10] - x[11] - x[12] - x[13] + x[27] + x[30] + x[33] + x[36] == 0)
    m.Equation(x[20] + x[22] + x[25] + x[28] + x[31] + x[32] + x[34] <= 83.247)
    m.Equation(x[21] + x[23] + x[26] + x[29] + x[35] <= 97.377)
    m.Equation(x[24] + x[27] + x[30] + x[33] + x[36] <= 93.107)
    t0 = m.Intermediate(7.567*x[20] - 12.032*x[0] - 11.569*x[1] - 12.097*x[2] - 12.132*x[3] - 12.032*x[4] - 11.569*x[5]
        - 10.198*x[6] - 12.097*x[7] - 12.132*x[8] - 12.032*x[9] - 11.569*x[10] - 10.198*x[11]
        - 12.097*x[12] - 12.132*x[13] + 7.567*x[21] + 6.687*x[22] + 6.687*x[23] + 6.687*x[24]
        + 7.129*x[25] + 7.129*x[26] + 7.129*x[27] + 4.938*x[28] + 4.938*x[29] + 4.938*x[30] + 9.691*x[31]
        + 5.796*x[32] + 5.796*x[33] + 6.689*x[34] + 6.689*x[35] + 6.689*x[36] - 5.345*x[37]
        - 4.882000000000001*x[38] - 5.409999999999999*x[39] - 5.444999999999999*x[40]
        - 3.069000000000001*x[41] - 5.003*x[42] - 2.3409999999999993*x[43] - 1.8780000000000001*x[44]
        - 4.402*x[45] - 6.300999999999999*x[46] - 6.335999999999999*x[47] + 21.067*x[48] + 9.755*x[49]
        + 2.487*x[50] + 3.563*x[51] + 20.838*x[52] + 17.609*x[53] + 5.657*x[54] + 11.662*x[55]
        + 16.105*x[56] + 23.289*x[57] + 6.669*x[58] + 10.123*x[59] + 20.208*x[60] + 12.777*x[61]
        + 11.032*x[62] + 17.619*x[63] + 15.731*x[64] + 10.852*x[65] + 12.984*x[66] + 13.248*x[67]
        + 8.155*x[68] + 14.488*x[69] + 10.763*x[70] + 7.784*x[71] + 22.837*x[72] + 4.362*x[73]
        + 12.505*x[74] + 8.064*x[75] + 17.413*x[76] + 13.452*x[77] + 21.809*x[78] + 12.599*x[79]
        + 2.119*x[80] + 17.241*x[81] + 21.467*x[82] + 21.3*x[83] + 10.765*x[84] + 2.239*x[85])
    t1 = m.Intermediate(20.29*x[86] + 18.901*x[87] + 15.484*x[88] + 4.077*x[89])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
