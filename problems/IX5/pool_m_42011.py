"""pool_m_42011

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  132 variables (31 integer), 73 equations, 61 slacks
Model:        71 variables, 73 constraints (12 equalities), 291 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1093.35080618, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42011.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=36.662))
    x.append(m.Var(0, lb=0, ub=37.392))
    x.append(m.Var(0, lb=0, ub=15.116))
    x.append(m.Var(0, lb=0, ub=46.073))
    x.append(m.Var(0, lb=0, ub=18.851))
    x.append(m.Var(0, lb=0, ub=18.797))
    x.append(m.Var(0, lb=0, ub=33.413))
    x.append(m.Var(0, lb=0, ub=19.209))
    x.append(m.Var(0, lb=0, ub=60.574))
    x.append(m.Var(0, lb=0, ub=24.027))
    x.append(m.Var(0, lb=0, ub=38.683))
    x.append(m.Var(2.815, lb=0.821, ub=4.809))
    x.append(m.Var(3.8525, lb=3.241, ub=4.464))
    x.append(m.Var(2.2805, lb=0.564, ub=3.997))
    x.append(m.Var(2.815, lb=0.821, ub=4.809))
    x.append(m.Var(3.8525, lb=3.241, ub=4.464))
    x.append(m.Var(2.2805, lb=0.564, ub=3.997))
    x.append(m.Var(2.815, lb=0.821, ub=4.809))
    x.append(m.Var(3.8525, lb=3.241, ub=4.464))
    x.append(m.Var(2.2805, lb=0.564, ub=3.997))
    x.append(m.Var(0, lb=0, ub=33.839))
    x.append(m.Var(0, lb=0, ub=17.799))
    x.append(m.Var(0, lb=0, ub=35.539))
    x.append(m.Var(0, lb=0, ub=35.721))
    x.append(m.Var(0, lb=0, ub=35.295))
    x.append(m.Var(0, lb=0, ub=29.843))
    x.append(m.Var(0, lb=0, ub=29.842))
    x.append(m.Var(0, lb=0, ub=24.227))
    x.append(m.Var(0, lb=0, ub=32.152))
    x.append(m.Var(0, lb=0, ub=35.468))
    x.append(m.Var(0, lb=0, ub=26.373))
    x.append(m.Var(0, lb=0, ub=18.788))
    x.append(m.Var(0, lb=0, ub=26.967))
    x.append(m.Var(0, lb=0, ub=36.506))
    x.append(m.Var(0, lb=0, ub=32.947))
    x.append(m.Var(0, lb=0, ub=20.49))
    x.append(m.Var(0, lb=0, ub=32.428))
    x.append(m.Var(0, lb=0, ub=20.734))
    x.append(m.Var(0, lb=0, ub=22.776))
    x.append(m.Var(0, lb=0, ub=21.37))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(31)]
    m.Equation(1.852*x[20] + 4.809*x[24] + 1.711*x[26] + 3.232*x[29] + 0.821*x[31] - x[11]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(3.593*x[20] + 3.38*x[24] + 3.398*x[26] + 4.464*x[29] + 3.241*x[31] - x[12]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(3.997*x[20] + 3.424*x[24] + 0.564*x[26] + 0.983*x[29] + 2.882*x[31] - x[13]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(2.159*x[22] + 4.809*x[25] + 3.761*x[27] - x[14]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(3.8*x[22] + 3.38*x[25] + 3.338*x[27] - x[15]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(2.7*x[22] + 3.424*x[25] + 0.591*x[27] - x[16]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(1.852*x[21] + 2.159*x[23] + 3.761*x[28] + 3.232*x[30] - x[17]*(x[7] + x[8] + x[9] + x[10]) == 0)
    m.Equation(3.593*x[21] + 3.8*x[23] + 3.338*x[28] + 4.464*x[30] - x[18]*(x[7] + x[8] + x[9] + x[10]) == 0)
    m.Equation(3.997*x[21] + 2.7*x[23] + 0.591*x[28] + 0.983*x[30] - x[19]*(x[7] + x[8] + x[9] + x[10]) == 0)
    m.Equation(x[14]*x[3] - 3.305*x[3] - 1.453*x[32] <= 0)
    m.Equation(x[15]*x[3] - 3.924*x[3] - 0.33099999999999996*x[32] <= 0)
    m.Equation(1.384*x[32] - 2.613*x[3] + x[16]*x[3] <= 0)
    m.Equation(x[11]*x[0] - 3.245*x[0] - 3.245*x[7] + x[17]*x[7] <= 0)
    m.Equation(x[12]*x[0] - 3.808*x[0] - 3.808*x[7] + x[18]*x[7] <= 0)
    m.Equation(x[13]*x[0] - 3.907*x[0] - 3.907*x[7] + x[19]*x[7] <= 0)
    m.Equation(0.9830000000000001*x[37] - 2.778*x[4] - 2.778*x[8] - 1.957*x[39] + x[14]*x[4] + x[17]*x[8] <= 0)
    m.Equation(x[15]*x[4] - 3.891*x[4] - 3.891*x[8] - 0.5529999999999999*x[37] - 0.6499999999999999*x[39] + x[18]*x[8] <= 0)
    m.Equation(0.9590000000000001*x[39] - 1.923*x[4] - 1.923*x[8] - 1.332*x[37] + x[16]*x[4] + x[19]*x[8] <= 0)
    m.Equation(1.3520000000000003*x[35] - 3.457*x[1] - 3.457*x[5] - 3.457*x[9] - 1.6049999999999998*x[33]
        - 1.7459999999999998*x[36] + x[11]*x[1] + x[14]*x[5] + x[17]*x[9] <= 0)
    m.Equation(x[12]*x[1] - 3.818*x[1] - 3.818*x[5] - 3.818*x[9] - 0.2250000000000001*x[33]
        - 0.43800000000000017*x[35] - 0.41999999999999993*x[36] + x[15]*x[5] + x[18]*x[9] <= 0)
    m.Equation(0.9179999999999997*x[33] - 3.079*x[1] - 3.079*x[5] - 3.079*x[9] + 0.34499999999999975*x[35]
        - 2.515*x[36] + x[13]*x[1] + x[16]*x[5] + x[19]*x[9] <= 0)
    m.Equation(0.04700000000000015*x[38] - 3.185*x[2] - 3.185*x[6] - 3.185*x[10] - 1.0260000000000002*x[34]
        + x[11]*x[2] + x[14]*x[6] + x[17]*x[10] <= 0)
    m.Equation(0.018999999999999684*x[34] - 3.781*x[2] - 3.781*x[6] - 3.781*x[10] + 0.6830000000000003*x[38]
        + x[12]*x[2] + x[15]*x[6] + x[18]*x[10] <= 0)
    m.Equation(x[13]*x[2] - 3.219*x[2] - 3.219*x[6] - 3.219*x[10] - 0.5189999999999997*x[34]
        - 2.2359999999999998*x[38] + x[16]*x[6] + x[19]*x[10] <= 0)
    m.Equation(x[20] - 33.839*x[40] <= 0)
    m.Equation(x[21] - 17.799*x[41] <= 0)
    m.Equation(x[22] - 35.539*x[42] <= 0)
    m.Equation(x[23] - 35.721*x[43] <= 0)
    m.Equation(x[24] - 35.295*x[44] <= 0)
    m.Equation(x[25] - 29.843*x[45] <= 0)
    m.Equation(x[26] - 29.842*x[46] <= 0)
    m.Equation(x[27] - 24.227*x[47] <= 0)
    m.Equation(x[28] - 32.152*x[48] <= 0)
    m.Equation(x[29] - 35.468*x[49] <= 0)
    m.Equation(x[30] - 26.373*x[50] <= 0)
    m.Equation(x[31] - 18.788*x[51] <= 0)
    m.Equation(x[0] - 36.662*x[52] <= 0)
    m.Equation(x[1] - 37.392*x[53] <= 0)
    m.Equation(x[2] - 15.116*x[54] <= 0)
    m.Equation(x[3] - 46.073*x[55] <= 0)
    m.Equation(x[4] - 18.851*x[56] <= 0)
    m.Equation(x[5] - 18.797*x[57] <= 0)
    m.Equation(x[6] - 33.413*x[58] <= 0)
    m.Equation(x[7] - 19.209*x[59] <= 0)
    m.Equation(x[8] - 60.574*x[60] <= 0)
    m.Equation(x[9] - 24.027*x[61] <= 0)
    m.Equation(x[10] - 38.683*x[62] <= 0)
    m.Equation(x[32] - 26.967*x[63] <= 0)
    m.Equation(x[33] - 36.506*x[64] <= 0)
    m.Equation(x[34] - 32.947*x[65] <= 0)
    m.Equation(x[35] - 20.49*x[66] <= 0)
    m.Equation(x[36] - 32.428*x[67] <= 0)
    m.Equation(x[37] - 20.734*x[68] <= 0)
    m.Equation(x[38] - 22.776*x[69] <= 0)
    m.Equation(x[39] - 21.37*x[70] <= 0)
    m.Equation(x[20] + x[21] + x[32] + x[33] <= 53.178)
    m.Equation(x[22] + x[23] + x[34] <= 35.959)
    m.Equation(x[24] + x[25] + x[35] <= 66.29)
    m.Equation(x[26] + x[36] <= 10.001)
    m.Equation(x[27] + x[28] + x[37] <= 51.904)
    m.Equation(x[29] + x[30] + x[38] <= 24.717)
    m.Equation(x[31] + x[39] <= 22.556)
    m.Equation(x[3] + x[32] <= 68.349)
    m.Equation(x[0] + x[7] <= 31.093)
    m.Equation(x[4] + x[8] + x[37] + x[39] <= 101.469)
    m.Equation(x[1] + x[5] + x[9] + x[33] + x[35] + x[36] <= 55.197)
    m.Equation(x[2] + x[6] + x[10] + x[34] + x[38] <= 19.655)
    m.Equation(x[20] - x[0] - x[1] - x[2] + x[24] + x[26] + x[29] + x[31] == 0)
    m.Equation(x[22] - x[3] - x[4] - x[5] - x[6] + x[25] + x[27] == 0)
    m.Equation(x[21] - x[7] - x[8] - x[9] - x[10] + x[23] + x[28] + x[30] == 0)
    m.Equation(x[20] + x[24] + x[26] + x[29] + x[31] <= 72.802)
    m.Equation(x[22] + x[25] + x[27] <= 43.372)
    m.Equation(x[21] + x[23] + x[28] + x[30] <= 65.858)
    m.Minimize(5.246*x[20] - 9.936*x[0] - 9.551*x[1] - 9.143*x[2] - 10.824*x[3] - 11.357*x[4] - 9.551*x[5]
        - 9.143*x[6] - 9.936*x[7] - 11.357*x[8] - 9.551*x[9] - 9.143*x[10] + 5.246*x[21] + 5.348*x[22]
        + 5.348*x[23] + 3.649*x[24] + 3.649*x[25] + 7.483*x[26] + 6.438*x[27] + 6.438*x[28] + 5.644*x[29]
        + 5.644*x[30] + 7.081*x[31] - 5.577999999999999*x[32] - 4.305*x[33] - 3.795000000000001*x[34]
        - 5.902*x[35] - 2.0680000000000005*x[36] - 4.919*x[37] - 3.4990000000000006*x[38]
        - 4.275999999999999*x[39] + 24.776*x[40] + 17.515*x[41] + 20.131*x[42] + 19.541*x[43]
        + 14.698*x[44] + 9.246*x[45] + 22.587*x[46] + 2.685*x[47] + 7.375*x[48] + 14.121*x[49]
        + 21.422*x[50] + 17.203*x[51] + 24.025*x[52] + 12.737*x[53] + 13.553*x[54] + 19.97*x[55]
        + 16.833*x[56] + 20.445*x[57] + 8.47*x[58] + 10.576*x[59] + 20.758*x[60] + 12.059*x[61]
        + 2.997*x[62] + 6.698*x[63] + 17.331*x[64] + 17.458*x[65] + 17.238*x[66] + 21.63*x[67]
        + 17.486*x[68] + 13.355*x[69] + 4.673*x[70])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
