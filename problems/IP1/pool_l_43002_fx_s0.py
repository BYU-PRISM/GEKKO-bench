"""pool_l_43002_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  94 variables (0 integer), 67 equations, 47 slacks
Model:        47 variables, 67 constraints (20 equalities), 202 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -1914.86780833, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_l_43002_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=16.108))
    x.append(m.Var(0, lb=0, ub=17.78))
    x.append(m.Var(0, lb=0, ub=85.19))
    x.append(m.Var(0, lb=0, ub=37.747))
    x.append(m.Var(0, lb=0, ub=21.804))
    x.append(m.Var(0, lb=0, ub=48.131))
    x.append(m.Var(0, lb=0, ub=64.565))
    x.append(m.Var(2.564, lb=0.744, ub=4.384))
    x.append(m.Var(2.7875, lb=0.986, ub=4.589))
    x.append(m.Var(2.8255000000000003, lb=0.932, ub=4.719))
    x.append(m.Var(2.564, lb=0.744, ub=4.384))
    x.append(m.Var(2.7875, lb=0.986, ub=4.589))
    x.append(m.Var(2.8255000000000003, lb=0.932, ub=4.719))
    x.append(m.Var(2.564, lb=0.744, ub=4.384))
    x.append(m.Var(2.7875, lb=0.986, ub=4.589))
    x.append(m.Var(2.8255000000000003, lb=0.932, ub=4.719))
    x.append(m.Var(2.564, lb=0.744, ub=4.384))
    x.append(m.Var(2.7875, lb=0.986, ub=4.589))
    x.append(m.Var(2.8255000000000003, lb=0.932, ub=4.719))
    x.append(m.Var(2.564, lb=0.744, ub=4.384))
    x.append(m.Var(2.7875, lb=0.986, ub=4.589))
    x.append(m.Var(2.8255000000000003, lb=0.932, ub=4.719))
    x.append(m.Var(0, lb=0, ub=37.371))
    x.append(m.Var(0, lb=0, ub=42.656))
    x.append(m.Var(0, lb=0, ub=32.416))
    x.append(m.Var(0, lb=0, ub=38.382))
    x.append(m.Var(0, lb=0, ub=43.417))
    x.append(m.Var(0, lb=0, ub=37.529))
    x.append(m.Var(0, lb=0, ub=38.992))
    x.append(m.Var(0, lb=0, ub=25.769))
    x.append(m.Var(0, lb=0, ub=26.358))
    x.append(m.Var(0, lb=0, ub=34.218))
    x.append(m.Var(0, lb=0, ub=29.477))
    x.append(m.Var(0, lb=0, ub=36.628))
    x.append(m.Var(0, lb=0, ub=15.723))
    x.append(m.Var(0, lb=0, ub=16.609))
    x.append(m.Var(0, lb=0, ub=37.945))
    x.append(m.Var(0, lb=0, ub=29.328))
    x.append(m.Var(0, lb=0, ub=32.251))
    x.append(m.Var(0, lb=0, ub=20.025))
    x.append(m.Var(0, lb=0, ub=37.376))
    x.append(m.Var(0, lb=0, ub=21.731))
    x.append(m.Var(0, lb=0, ub=39.896))
    x.append(m.Var(0, lb=0, ub=21.25))
    x.append(m.Var(0, lb=0, ub=28.82))
    x.append(m.Var(0, lb=0, ub=24.653))
    x.append(m.Var(0, lb=0, ub=31.577))
    m.Equation(0.744*x[30] - x[7]*(x[0] + x[1]) == 0)
    m.Equation(3.897*x[30] - x[8]*(x[0] + x[1]) == 0)
    m.Equation(1.472*x[30] - x[9]*(x[0] + x[1]) == 0)
    m.Equation(1.053*x[22] + 3.371*x[24] + 4.384*x[26] - x[10]*(x[2] + x[3]) == 0)
    m.Equation(4.134*x[22] + 4.589*x[24] + 2.124*x[26] - x[11]*(x[2] + x[3]) == 0)
    m.Equation(1.839*x[22] + 0.932*x[24] + 2.536*x[26] - x[12]*(x[2] + x[3]) == 0)
    m.Equation(4.384*x[27] - x[13]*x[4] == 0)
    m.Equation(2.124*x[27] - x[14]*x[4] == 0)
    m.Equation(2.536*x[27] - x[15]*x[4] == 0)
    m.Equation(1.053*x[23] + 2.949*x[28] - x[16]*x[5] == 0)
    m.Equation(4.134*x[23] + 3.361*x[28] - x[17]*x[5] == 0)
    m.Equation(1.839*x[23] + 3.137*x[28] - x[18]*x[5] == 0)
    m.Equation(3.371*x[25] + 2.949*x[29] + 0.744*x[31] - x[19]*x[6] == 0)
    m.Equation(4.589*x[25] + 3.361*x[29] + 3.897*x[31] - x[20]*x[6] == 0)
    m.Equation(0.932*x[25] + 3.137*x[29] + 1.472*x[31] - x[21]*x[6] == 0)
    m.Equation(0.42200000000000015*x[35] - 2.949*x[2] - 0.29400000000000004*x[41] + x[10]*x[2] <= 0)
    m.Equation(0.7570000000000006*x[35] - 3.832*x[2] - 2.846*x[41] + x[11]*x[2] <= 0)
    m.Equation(0.7479999999999998*x[41] - 2.486*x[2] - 1.5540000000000003*x[35] + x[12]*x[2] <= 0)
    m.Equation(0.02400000000000002*x[33] - 2.852*x[0] + 0.5190000000000001*x[36] - 0.19700000000000006*x[42]
        + x[7]*x[0] <= 0)
    m.Equation(0.42799999999999994*x[33] - 3.822*x[0] + 0.7670000000000003*x[36] - 2.8360000000000003*x[42]
        + x[8]*x[0] <= 0)
    m.Equation(2.616*x[33] - 2.103*x[0] - 1.1710000000000003*x[36] + 1.1309999999999998*x[42] + x[9]*x[0] <= 0)
    m.Equation(x[10]*x[3] - 3.367*x[3] - 3.367*x[4] - 0.4910000000000001*x[34] + x[13]*x[4] <= 0)
    m.Equation(0.77*x[34] - 3.48*x[3] - 3.48*x[4] + x[11]*x[3] + x[14]*x[4] <= 0)
    m.Equation(2.0930000000000004*x[34] - 2.626*x[3] - 2.626*x[4] + x[12]*x[3] + x[15]*x[4] <= 0)
    m.Equation(x[7]*x[1] - 2.998*x[1] - 0.9330000000000003*x[39] - 0.3430000000000004*x[44] <= 0)
    m.Equation(1.786*x[39] - 2.621*x[1] - 1.635*x[44] + x[8]*x[1] <= 0)
    m.Equation(0.2330000000000001*x[44] - 3.001*x[1] - 0.07499999999999973*x[39] + x[9]*x[1] <= 0)
    m.Equation(1.3660000000000005*x[37] - 3.018*x[5] - 0.9529999999999998*x[40] + 0.8080000000000003*x[45]
        + x[16]*x[5] <= 0)
    m.Equation(0.7989999999999999*x[40] - 3.608*x[5] - 1.484*x[37] - 0.2549999999999999*x[45] + x[17]*x[5] <= 0)
    m.Equation(0.20699999999999985*x[37] - 2.329*x[5] + 0.597*x[40] - 0.7220000000000002*x[45] + x[18]*x[5] <= 0)
    m.Equation(0.14100000000000001*x[32] - 3.07*x[6] + x[19]*x[6] <= 0)
    m.Equation(0.6150000000000002*x[32] - 3.941*x[6] + x[20]*x[6] <= 0)
    m.Equation(x[21]*x[6] - 2.045*x[6] - 0.6849999999999998*x[32] <= 0)
    m.Equation(x[22] + x[23] <= 56.881)
    m.Equation(x[32] <= 10.001)
    m.Equation(x[33] + x[34] <= 26.474)
    m.Equation(x[24] + x[25] + x[35] + x[36] <= 95.415)
    m.Equation(x[26] + x[27] + x[37] <= 74.853)
    m.Equation(x[28] + x[29] <= 43.412)
    m.Equation(x[38] + x[39] + x[40] <= 40.817)
    m.Equation(x[41] + x[42] + x[43] + x[44] <= 61.494)
    m.Equation(x[45] + x[46] <= 32.94)
    m.Equation(x[30] + x[31] <= 18.723)
    m.Equation(x[2] + x[35] + x[41] <= 93.949)
    m.Equation(x[0] + x[33] + x[36] + x[42] <= 56.801)
    m.Equation(x[3] + x[4] + x[34] <= 70.887)
    m.Equation(x[38] + x[43] <= 27.69)
    m.Equation(x[1] + x[39] + x[44] <= 48.139)
    m.Equation(x[5] + x[37] + x[40] + x[45] <= 93.493)
    m.Equation(x[6] + x[32] <= 56.853)
    m.Equation(x[46] <= 10.001)
    m.Equation(x[30] - x[0] - x[1] == 0)
    m.Equation(x[22] - x[2] - x[3] + x[24] + x[26] == 0)
    m.Equation(x[27] - x[4] == 0)
    m.Equation(x[23] - x[5] + x[28] == 0)
    m.Equation(x[25] - x[6] + x[29] + x[31] == 0)
    m.Equation(x[30] <= 75.545)
    m.Equation(x[22] + x[24] + x[26] <= 101.773)
    m.Equation(x[27] <= 15.891)
    m.Equation(x[23] + x[28] <= 90.057)
    m.Equation(x[25] + x[29] + x[31] <= 65.32)
    m.Equation(0.08799999999999963*x[43] - 0.5020000000000002*x[38] <= 0)
    m.Equation(1.6510000000000002*x[38] - 1.7699999999999998*x[43] <= 0)
    m.Equation(-(0.4089999999999998*x[38]) - 0.10099999999999998*x[43] <= 0)
    m.Equation(-(0.11799999999999988*x[46]) <= 0)
    m.Equation(-(0.4069999999999996*x[46]) <= 0)
    m.Equation(-(1.461*x[46]) <= 0)
    m.Minimize(6.301*x[22] - 10.789*x[0] - 10.946*x[1] - 10.943*x[2] - 9.721*x[3] - 9.721*x[4] - 10.072*x[5]
        - 11.444*x[6] + 6.301*x[23] + 5.709*x[24] + 5.709*x[25] + 5.418*x[26] + 5.418*x[27] + 5.492*x[28]
        + 5.492*x[29] + 7.69*x[30] + 7.69*x[31] - 6.114000000000001*x[32] - 7.06*x[33] - 5.992*x[34]
        - 5.234*x[35] - 5.08*x[36] - 4.653999999999999*x[37] - 7.316000000000001*x[38] - 6.093*x[39]
        - 5.218999999999999*x[40] - 4.329*x[41] - 4.175*x[42] - 5.555000000000001*x[43] - 4.332*x[44]
        - 4.784999999999999*x[45] - 3.9099999999999993*x[46] + 351.739)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
