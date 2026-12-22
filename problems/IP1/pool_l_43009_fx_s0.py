"""pool_l_43009_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  84 variables (0 integer), 51 equations, 36 slacks
Model:        48 variables, 51 constraints (15 equalities), 209 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -3203.50606113, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_l_43009_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=72.799))
    x.append(m.Var(0, lb=0, ub=95.991))
    x.append(m.Var(0, lb=0, ub=78.009))
    x.append(m.Var(0, lb=0, ub=203.983))
    x.append(m.Var(0, lb=0, ub=65.764))
    x.append(m.Var(0, lb=0, ub=19.448))
    x.append(m.Var(0, lb=0, ub=30.802))
    x.append(m.Var(0, lb=0, ub=26.427))
    x.append(m.Var(0, lb=0, ub=115.603))
    x.append(m.Var(2.7795, lb=0.641, ub=4.918))
    x.append(m.Var(2.6725000000000003, lb=0.514, ub=4.831))
    x.append(m.Var(2.7795, lb=0.641, ub=4.918))
    x.append(m.Var(2.6725000000000003, lb=0.514, ub=4.831))
    x.append(m.Var(2.7795, lb=0.641, ub=4.918))
    x.append(m.Var(2.6725000000000003, lb=0.514, ub=4.831))
    x.append(m.Var(2.7795, lb=0.641, ub=4.918))
    x.append(m.Var(2.6725000000000003, lb=0.514, ub=4.831))
    x.append(m.Var(2.7795, lb=0.641, ub=4.918))
    x.append(m.Var(2.6725000000000003, lb=0.514, ub=4.831))
    x.append(m.Var(0, lb=0, ub=24.588))
    x.append(m.Var(0, lb=0, ub=22.007))
    x.append(m.Var(0, lb=0, ub=29.371))
    x.append(m.Var(0, lb=0, ub=16.459))
    x.append(m.Var(0, lb=0, ub=22.642))
    x.append(m.Var(0, lb=0, ub=25.977))
    x.append(m.Var(0, lb=0, ub=32.169))
    x.append(m.Var(0, lb=0, ub=30.836))
    x.append(m.Var(0, lb=0, ub=31.528))
    x.append(m.Var(0, lb=0, ub=36.332))
    x.append(m.Var(0, lb=0, ub=35.682))
    x.append(m.Var(0, lb=0, ub=24.202))
    x.append(m.Var(0, lb=0, ub=16.891))
    x.append(m.Var(0, lb=0, ub=31.744))
    x.append(m.Var(0, lb=0, ub=31.838))
    x.append(m.Var(0, lb=0, ub=31.711))
    x.append(m.Var(0, lb=0, ub=49.627))
    x.append(m.Var(0, lb=0, ub=18.944))
    x.append(m.Var(0, lb=0, ub=24.674))
    x.append(m.Var(0, lb=0, ub=34.916))
    x.append(m.Var(0, lb=0, ub=29.374))
    x.append(m.Var(0, lb=0, ub=31.708))
    x.append(m.Var(0, lb=0, ub=35.772))
    x.append(m.Var(0, lb=0, ub=31.471))
    x.append(m.Var(0, lb=0, ub=27.188))
    x.append(m.Var(0, lb=0, ub=38.715))
    x.append(m.Var(0, lb=0, ub=29.91))
    x.append(m.Var(0, lb=0, ub=30.845))
    x.append(m.Var(0, lb=0, ub=33.394))
    m.Equation(4.586*x[19] + 4.259*x[23] + 1.895*x[26] + 0.753*x[31] - x[9]*x[0] == 0)
    m.Equation(0.514*x[19] + 1.941*x[23] + 2.742*x[26] + 4.831*x[31] - x[10]*x[0] == 0)
    m.Equation(4.259*x[24] + 3.445*x[25] + 4.763*x[29] + 3.78*x[34] - x[11]*(x[1] + x[2]) == 0)
    m.Equation(1.941*x[24] + 4.356*x[25] + 1.978*x[29] + 0.604*x[34] - x[12]*(x[1] + x[2]) == 0)
    m.Equation(4.586*x[20] + 3.037*x[30] + 3.78*x[35] + 4.918*x[37] - x[13]*x[3] == 0)
    m.Equation(0.514*x[20] + 3.402*x[30] + 0.604*x[35] + 3.862*x[37] - x[14]*x[3] == 0)
    m.Equation(0.641*x[22] + 1.895*x[27] + 0.753*x[32] + 3.78*x[36] - x[15]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(4.071*x[22] + 2.742*x[27] + 4.831*x[32] + 0.604*x[36] - x[16]*(x[4] + x[5] + x[6]) == 0)
    m.Equation(4.586*x[21] + 1.895*x[28] + 0.753*x[33] - x[17]*(x[7] + x[8]) == 0)
    m.Equation(0.514*x[21] + 2.742*x[28] + 4.831*x[33] - x[18]*(x[7] + x[8]) == 0)
    m.Equation(0.6730000000000005*x[40] - 3.586*x[7] + x[17]*x[7] <= 0)
    m.Equation(x[18]*x[7] - 2.229*x[7] - 0.28800000000000003*x[40] <= 0)
    m.Equation(1.7809999999999997*x[44] - 2.982*x[4] + 0.054999999999999716*x[45] + x[15]*x[4] <= 0)
    m.Equation(0.28600000000000003*x[45] - 3.116*x[4] - 1.1380000000000001*x[44] + x[16]*x[4] <= 0)
    m.Equation(0.18599999999999994*x[47] - 3.594*x[1] - 3.594*x[8] + x[11]*x[1] + x[17]*x[8] <= 0)
    m.Equation(x[12]*x[1] - 2.257*x[1] - 2.257*x[8] - 1.653*x[47] + x[18]*x[8] <= 0)
    m.Equation(x[9]*x[0] - 3.372*x[0] - 3.372*x[5] - 0.33499999999999996*x[46] + x[15]*x[5] <= 0)
    m.Equation(0.823*x[46] - 2.579*x[0] - 2.579*x[5] + x[10]*x[0] + x[16]*x[5] <= 0)
    m.Equation(x[13]*x[3] - 3.508*x[3] - 3.508*x[6] + x[15]*x[6] <= 0)
    m.Equation(x[14]*x[3] - 2.133*x[3] - 2.133*x[6] + x[16]*x[6] <= 0)
    m.Equation(1.3210000000000002*x[38] - 3.265*x[2] - 2.624*x[39] + x[11]*x[2] <= 0)
    m.Equation(1.154*x[39] - 2.917*x[2] - 2.4029999999999996*x[38] + x[12]*x[2] <= 0)
    m.Equation(x[19] + x[20] + x[21] + x[38] <= 108.661)
    m.Equation(x[22] + x[39] <= 28.71)
    m.Equation(x[23] + x[24] + x[40] + x[41] <= 116.782)
    m.Equation(x[25] + x[42] <= 47.263)
    m.Equation(x[26] + x[27] + x[28] + x[43] <= 91.175)
    m.Equation(x[29] + x[44] <= 51.925)
    m.Equation(x[30] + x[45] + x[46] <= 80.446)
    m.Equation(x[31] + x[32] + x[33] <= 69.132)
    m.Equation(x[34] + x[35] + x[36] + x[47] <= 118.802)
    m.Equation(x[37] <= 24.447)
    m.Equation(x[7] + x[40] <= 49.646)
    m.Equation(x[4] + x[44] + x[45] <= 74.499)
    m.Equation(x[1] + x[8] + x[47] <= 187.852)
    m.Equation(x[41] + x[42] + x[43] <= 72.443)
    m.Equation(x[0] + x[5] + x[46] <= 114.205)
    m.Equation(x[3] + x[6] <= 149.114)
    m.Equation(x[2] + x[38] + x[39] <= 122.263)
    m.Equation(x[19] - x[0] + x[23] + x[26] + x[31] == 0)
    m.Equation(x[24] - x[1] - x[2] + x[25] + x[29] + x[34] == 0)
    m.Equation(x[20] - x[3] + x[30] + x[35] + x[37] == 0)
    m.Equation(x[22] - x[4] - x[5] - x[6] + x[27] + x[32] + x[36] == 0)
    m.Equation(x[21] - x[7] - x[8] + x[28] + x[33] == 0)
    m.Equation(x[19] + x[23] + x[26] + x[31] <= 67.982)
    m.Equation(x[24] + x[25] + x[29] + x[34] <= 173.775)
    m.Equation(x[20] + x[30] + x[35] + x[37] <= 124.528)
    m.Equation(x[22] + x[27] + x[32] + x[36] <= 161.333)
    m.Equation(x[21] + x[28] + x[33] <= 110.868)
    m.Equation(0.2060000000000004*x[41] - 0.6080000000000001*x[42] - 2.158*x[43] <= 0)
    m.Equation(1.52*x[42] - 0.8949999999999998*x[41] - 0.09399999999999986*x[43] <= 0)
    m.Minimize(6.317*x[19] - 11.538*x[0] - 10.414*x[1] - 9.859*x[2] - 10.979*x[3] - 11.324*x[4] - 11.538*x[5]
        - 10.979*x[6] - 11.104*x[7] - 10.414*x[8] + 6.317*x[20] + 6.317*x[21] + 6.973*x[22] + 5.276*x[23]
        + 5.276*x[24] + 3.81*x[25] + 6.554*x[26] + 6.554*x[27] + 6.554*x[28] + 4.694*x[29] + 5.514*x[30]
        + 5.961*x[31] + 5.961*x[32] + 5.961*x[33] + 7.023*x[34] + 7.023*x[35] + 7.023*x[36] + 3.469*x[37]
        - 3.542*x[38] - 2.886*x[39] - 5.827999999999999*x[40] - 4.5920000000000005*x[41] - 6.058*x[42]
        - 3.314*x[43] - 6.63*x[44] - 5.81*x[45] - 6.024*x[46] - 3.391*x[47] + 396.048)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
