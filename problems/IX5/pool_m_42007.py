"""pool_m_42007

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  147 variables (36 integer), 78 equations, 66 slacks
Model:        81 variables, 78 constraints (12 equalities), 342 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1529.02259014, best known (SCIP on the source file)
Checked:      model equals the source; not solved in the time limit
Source:       pool_m_42007.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=35.745))
    x.append(m.Var(0, lb=0, ub=103.424))
    x.append(m.Var(0, lb=0, ub=20.113))
    x.append(m.Var(0, lb=0, ub=110.908))
    x.append(m.Var(0, lb=0, ub=23.694))
    x.append(m.Var(0, lb=0, ub=142.636))
    x.append(m.Var(0, lb=0, ub=18.874))
    x.append(m.Var(0, lb=0, ub=17.491))
    x.append(m.Var(0, lb=0, ub=32.907))
    x.append(m.Var(2.4065, lb=0.672, ub=4.141))
    x.append(m.Var(2.7510000000000003, lb=1.012, ub=4.49))
    x.append(m.Var(3.3205, lb=1.8, ub=4.841))
    x.append(m.Var(2.4065, lb=0.672, ub=4.141))
    x.append(m.Var(2.7510000000000003, lb=1.012, ub=4.49))
    x.append(m.Var(3.3205, lb=1.8, ub=4.841))
    x.append(m.Var(2.4065, lb=0.672, ub=4.141))
    x.append(m.Var(2.7510000000000003, lb=1.012, ub=4.49))
    x.append(m.Var(3.3205, lb=1.8, ub=4.841))
    x.append(m.Var(0, lb=0, ub=31.522))
    x.append(m.Var(0, lb=0, ub=32.566))
    x.append(m.Var(0, lb=0, ub=40.791))
    x.append(m.Var(0, lb=0, ub=30.487))
    x.append(m.Var(0, lb=0, ub=45.506))
    x.append(m.Var(0, lb=0, ub=37.716))
    x.append(m.Var(0, lb=0, ub=35.761))
    x.append(m.Var(0, lb=0, ub=25.835))
    x.append(m.Var(0, lb=0, ub=43.956))
    x.append(m.Var(0, lb=0, ub=31.098))
    x.append(m.Var(0, lb=0, ub=31.944))
    x.append(m.Var(0, lb=0, ub=28.301))
    x.append(m.Var(0, lb=0, ub=16.459))
    x.append(m.Var(0, lb=0, ub=22.567))
    x.append(m.Var(0, lb=0, ub=41.731))
    x.append(m.Var(0, lb=0, ub=22.905))
    x.append(m.Var(0, lb=0, ub=25.696))
    x.append(m.Var(0, lb=0, ub=19.45))
    x.append(m.Var(0, lb=0, ub=34.058))
    x.append(m.Var(0, lb=0, ub=18.711))
    x.append(m.Var(0, lb=0, ub=18.268))
    x.append(m.Var(0, lb=0, ub=20.564))
    x.append(m.Var(0, lb=0, ub=18.912))
    x.append(m.Var(0, lb=0, ub=25.601))
    x.append(m.Var(0, lb=0, ub=25.185))
    x.append(m.Var(0, lb=0, ub=37.405))
    x.append(m.Var(0, lb=0, ub=29.903))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(36)]
    m.Equation(1.379*x[22] + 4.141*x[25] + 3.915*x[28] + 0.672*x[30] + 3.532*x[33] - x[9]*(x[0] + x[1]) == 0)
    m.Equation(1.09*x[22] + 4.49*x[25] + 2.969*x[28] + 1.904*x[30] + 3.659*x[33] - x[10]*(x[0] + x[1]) == 0)
    m.Equation(4.047*x[22] + 2.491*x[25] + 4.064*x[28] + 4.841*x[30] + 4.747*x[33] - x[11]*(x[0] + x[1]) == 0)
    m.Equation(3.264*x[18] + 0.789*x[20] + 1.379*x[23] + 4.141*x[26] + 3.915*x[29] + 0.672*x[31] + 3.532*x[34]
        - x[12]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(1.012*x[18] + 3.681*x[20] + 1.09*x[23] + 4.49*x[26] + 2.969*x[29] + 1.904*x[31] + 3.659*x[34]
        - x[13]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(2.623*x[18] + 1.8*x[20] + 4.047*x[23] + 2.491*x[26] + 4.064*x[29] + 4.841*x[31] + 4.747*x[34]
        - x[14]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(3.264*x[19] + 0.789*x[21] + 1.379*x[24] + 4.141*x[27] + 0.672*x[32] + 3.532*x[35]
        - x[15]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(1.012*x[19] + 3.681*x[21] + 1.09*x[24] + 4.49*x[27] + 1.904*x[32] + 3.659*x[35]
        - x[16]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(2.623*x[19] + 1.8*x[21] + 4.047*x[24] + 2.491*x[27] + 4.841*x[32] + 4.747*x[35]
        - x[17]*(x[5] + x[6] + x[7] + x[8]) == 0)
    m.Equation(x[12]*x[2] - 1.894*x[2] - 1.894*x[5] - 0.5149999999999999*x[37] + x[15]*x[5] <= 0)
    m.Equation(x[13]*x[2] - 2.192*x[2] - 2.192*x[5] - 1.102*x[37] + x[16]*x[5] <= 0)
    m.Equation(0.5699999999999998*x[37] - 3.477*x[2] - 3.477*x[5] + x[14]*x[2] + x[17]*x[5] <= 0)
    m.Equation(1.601*x[41] - 2.54*x[0] - 2.54*x[3] - 1.161*x[38] + x[9]*x[0] + x[12]*x[3] <= 0)
    m.Equation(1.866*x[41] - 2.624*x[0] - 2.624*x[3] - 1.534*x[38] + x[10]*x[0] + x[13]*x[3] <= 0)
    m.Equation(0.5009999999999999*x[38] - 3.546*x[0] - 3.546*x[3] - 1.0549999999999997*x[41] + x[11]*x[0] + x[14]*x[3] <= 0)
    m.Equation(x[15]*x[6] - 1.556*x[6] <= 0)
    m.Equation(x[16]*x[6] - 3.592*x[6] <= 0)
    m.Equation(x[17]*x[6] - 3.998*x[6] <= 0)
    m.Equation(x[9]*x[1] - 3.059*x[1] - 3.059*x[7] - 1.6800000000000002*x[39] - 2.387*x[43] + x[15]*x[7] <= 0)
    m.Equation(x[10]*x[1] - 2.742*x[1] - 2.742*x[7] - 1.652*x[39] - 0.8380000000000001*x[43] + x[16]*x[7] <= 0)
    m.Equation(0.7359999999999998*x[43] - 4.105*x[1] - 4.105*x[7] - 0.05800000000000072*x[39] + x[11]*x[1]
        + x[17]*x[7] <= 0)
    m.Equation(1.56*x[42] - 2.581*x[4] - 2.581*x[8] - 1.7919999999999998*x[36] - 1.202*x[40]
        + 0.9510000000000001*x[44] + x[12]*x[4] + x[15]*x[8] <= 0)
    m.Equation(0.43599999999999994*x[36] - 3.245*x[4] - 3.245*x[8] - 2.1550000000000002*x[40] + 1.245*x[42]
        + 0.4139999999999997*x[44] + x[13]*x[4] + x[16]*x[8] <= 0)
    m.Equation(0.8799999999999999*x[40] - 3.167*x[4] - 3.167*x[8] - 1.3669999999999998*x[36]
        - 0.6759999999999997*x[42] + 1.58*x[44] + x[14]*x[4] + x[17]*x[8] <= 0)
    m.Equation(x[18] - 31.522*x[45] <= 0)
    m.Equation(x[19] - 32.566*x[46] <= 0)
    m.Equation(x[20] - 40.791*x[47] <= 0)
    m.Equation(x[21] - 30.487*x[48] <= 0)
    m.Equation(x[22] - 45.506*x[49] <= 0)
    m.Equation(x[23] - 37.716*x[50] <= 0)
    m.Equation(x[24] - 35.761*x[51] <= 0)
    m.Equation(x[25] - 25.835*x[52] <= 0)
    m.Equation(x[26] - 43.956*x[53] <= 0)
    m.Equation(x[27] - 31.098*x[54] <= 0)
    m.Equation(x[28] - 31.944*x[55] <= 0)
    m.Equation(x[29] - 28.301*x[56] <= 0)
    m.Equation(x[30] - 16.459*x[57] <= 0)
    m.Equation(x[31] - 22.567*x[58] <= 0)
    m.Equation(x[32] - 41.731*x[59] <= 0)
    m.Equation(x[33] - 22.905*x[60] <= 0)
    m.Equation(x[34] - 25.696*x[61] <= 0)
    m.Equation(x[35] - 19.45*x[62] <= 0)
    m.Equation(x[0] - 35.745*x[63] <= 0)
    m.Equation(x[1] - 103.424*x[64] <= 0)
    m.Equation(x[2] - 20.113*x[65] <= 0)
    m.Equation(x[3] - 110.908*x[66] <= 0)
    m.Equation(x[4] - 23.694*x[67] <= 0)
    m.Equation(x[5] - 142.636*x[68] <= 0)
    m.Equation(x[6] - 18.874*x[69] <= 0)
    m.Equation(x[7] - 17.491*x[70] <= 0)
    m.Equation(x[8] - 32.907*x[71] <= 0)
    m.Equation(x[36] - 34.058*x[72] <= 0)
    m.Equation(x[37] - 18.711*x[73] <= 0)
    m.Equation(x[38] - 18.268*x[74] <= 0)
    m.Equation(x[39] - 20.564*x[75] <= 0)
    m.Equation(x[40] - 18.912*x[76] <= 0)
    m.Equation(x[41] - 25.601*x[77] <= 0)
    m.Equation(x[42] - 25.185*x[78] <= 0)
    m.Equation(x[43] - 37.405*x[79] <= 0)
    m.Equation(x[44] - 29.903*x[80] <= 0)
    m.Equation(x[18] + x[19] <= 66.618)
    m.Equation(x[20] + x[21] + x[36] <= 59.921)
    m.Equation(x[22] + x[23] + x[24] + x[37] + x[38] + x[39] + x[40] <= 119.527)
    m.Equation(x[25] + x[26] + x[27] + x[41] + x[42] <= 59.021)
    m.Equation(x[28] + x[29] <= 25.389)
    m.Equation(x[30] + x[31] + x[32] + x[43] <= 47.171)
    m.Equation(x[33] + x[34] + x[35] + x[44] <= 25.656)
    m.Equation(x[2] + x[5] + x[37] <= 115.541)
    m.Equation(x[0] + x[3] + x[38] + x[41] <= 137.602)
    m.Equation(x[6] <= 10.001)
    m.Equation(x[1] + x[7] + x[39] + x[43] <= 71.628)
    m.Equation(x[4] + x[8] + x[36] + x[40] + x[42] + x[44] <= 37.167)
    m.Equation(x[22] - x[0] - x[1] + x[25] + x[28] + x[30] + x[33] == 0)
    m.Equation(x[18] - x[2] - x[3] - x[4] + x[20] + x[23] + x[26] + x[29] + x[31] + x[34] == 0)
    m.Equation(x[19] - x[5] - x[6] - x[7] - x[8] + x[21] + x[24] + x[27] + x[32] + x[35] == 0)
    m.Equation(x[22] + x[25] + x[28] + x[30] + x[33] <= 89.444)
    m.Equation(x[18] + x[20] + x[23] + x[26] + x[29] + x[31] + x[34] <= 132.056)
    m.Equation(x[19] + x[21] + x[24] + x[27] + x[32] + x[35] <= 128.516)
    m.Minimize(6.858*x[18] - 11.284*x[0] - 10.182*x[1] - 12.147*x[2] - 11.284*x[3] - 11.26*x[4] - 12.147*x[5]
        - 10.551*x[6] - 10.182*x[7] - 11.26*x[8] + 6.858*x[19] + 7.188*x[20] + 7.188*x[21] + 7.316*x[22]
        + 7.316*x[23] + 7.316*x[24] + 4.726*x[25] + 4.726*x[26] + 4.726*x[27] + 4.374*x[28] + 4.374*x[29]
        + 6.65*x[30] + 6.65*x[31] + 6.65*x[32] + 3.608*x[33] + 3.608*x[34] + 3.608*x[35] - 4.072*x[36]
        - 4.831*x[37] - 3.968000000000001*x[38] - 2.8660000000000005*x[39] - 3.944*x[40]
        - 6.558000000000001*x[41] - 6.534*x[42] - 3.532*x[43] - 7.651999999999999*x[44] + 15.153*x[45]
        + 3.931*x[46] + 23.906*x[47] + 15.176*x[48] + 15.448*x[49] + 15.271*x[50] + 12.562*x[51]
        + 21.944*x[52] + 16.351*x[53] + 24.654*x[54] + 7.85*x[55] + 6.144*x[56] + 4.149*x[57]
        + 22.031*x[58] + 15.391*x[59] + 10.334*x[60] + 7.892*x[61] + 13.464*x[62] + 20.496*x[63]
        + 4.982*x[64] + 10.071*x[65] + 22.199*x[66] + 20*x[67] + 9.206*x[68] + 24.705*x[69] + 5.099*x[70]
        + 3.291*x[71] + 14.179*x[72] + 2.884*x[73] + 21.947*x[74] + 5.558*x[75] + 16.21*x[76]
        + 5.868*x[77] + 5.568*x[78] + 17.218*x[79] + 6.561*x[80])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
