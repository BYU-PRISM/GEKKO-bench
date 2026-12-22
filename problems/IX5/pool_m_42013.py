"""pool_m_42013

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  160 variables (43 integer), 77 equations, 68 slacks
Model:        92 variables, 77 constraints (9 equalities), 361 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -2200.66338695, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42013.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=36.06))
    x.append(m.Var(0, lb=0, ub=39.271))
    x.append(m.Var(0, lb=0, ub=101.023))
    x.append(m.Var(0, lb=0, ub=18.234))
    x.append(m.Var(0, lb=0, ub=26.835))
    x.append(m.Var(0, lb=0, ub=20.023))
    x.append(m.Var(0, lb=0, ub=108.932))
    x.append(m.Var(0, lb=0, ub=21.309))
    x.append(m.Var(0, lb=0, ub=214.976))
    x.append(m.Var(0, lb=0, ub=36.85))
    x.append(m.Var(0, lb=0, ub=25.236))
    x.append(m.Var(0, lb=0, ub=23.581))
    x.append(m.Var(2.3755, lb=1.067, ub=3.684))
    x.append(m.Var(2.9215, lb=0.906, ub=4.937))
    x.append(m.Var(2.3755, lb=1.067, ub=3.684))
    x.append(m.Var(2.9215, lb=0.906, ub=4.937))
    x.append(m.Var(2.3755, lb=1.067, ub=3.684))
    x.append(m.Var(2.9215, lb=0.906, ub=4.937))
    x.append(m.Var(0, lb=0, ub=48.3))
    x.append(m.Var(0, lb=0, ub=26.548))
    x.append(m.Var(0, lb=0, ub=48.503))
    x.append(m.Var(0, lb=0, ub=37.609))
    x.append(m.Var(0, lb=0, ub=23.871))
    x.append(m.Var(0, lb=0, ub=27.193))
    x.append(m.Var(0, lb=0, ub=33.947))
    x.append(m.Var(0, lb=0, ub=47.518))
    x.append(m.Var(0, lb=0, ub=20.303))
    x.append(m.Var(0, lb=0, ub=30.42))
    x.append(m.Var(0, lb=0, ub=34.32))
    x.append(m.Var(0, lb=0, ub=32.708))
    x.append(m.Var(0, lb=0, ub=34.978))
    x.append(m.Var(0, lb=0, ub=33.416))
    x.append(m.Var(0, lb=0, ub=15.434))
    x.append(m.Var(0, lb=0, ub=26.195))
    x.append(m.Var(0, lb=0, ub=32.854))
    x.append(m.Var(0, lb=0, ub=36.074))
    x.append(m.Var(0, lb=0, ub=39.417))
    x.append(m.Var(0, lb=0, ub=27.101))
    x.append(m.Var(0, lb=0, ub=22.451))
    x.append(m.Var(0, lb=0, ub=28.254))
    x.append(m.Var(0, lb=0, ub=26.671))
    x.append(m.Var(0, lb=0, ub=29.789))
    x.append(m.Var(0, lb=0, ub=39.576))
    x.append(m.Var(0, lb=0, ub=23.641))
    x.append(m.Var(0, lb=0, ub=26.214))
    x.append(m.Var(0, lb=0, ub=25.463))
    x.append(m.Var(0, lb=0, ub=16.958))
    x.append(m.Var(0, lb=0, ub=26.584))
    x.append(m.Var(0, lb=0, ub=31.104))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(43)]
    m.Equation(1.324*x[18] + 3.137*x[21] + 1.067*x[23] + 1.896*x[28] + 3.684*x[31] - x[12]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(2.203*x[18] + 0.906*x[21] + 4.937*x[23] + 3.193*x[28] + 4.719*x[31] - x[13]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.324*x[19] + 1.067*x[24] + 1.237*x[26] + 1.896*x[29] + 1.317*x[33] - x[14]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(2.203*x[19] + 4.937*x[24] + 3.325*x[26] + 3.193*x[29] + 2.062*x[33] - x[15]*(x[3] + x[4] + x[5] + x[6]) == 0)
    m.Equation(1.324*x[20] + 3.137*x[22] + 1.067*x[25] + 1.237*x[27] + 1.896*x[30] + 3.684*x[32] + 1.317*x[34]
        - x[16]*(x[7] + x[8] + x[9] + x[10] + x[11]) == 0)
    m.Equation(2.203*x[20] + 0.906*x[22] + 4.937*x[25] + 3.325*x[27] + 3.193*x[30] + 4.719*x[32] + 2.062*x[34]
        - x[17]*(x[7] + x[8] + x[9] + x[10] + x[11]) == 0)
    m.Equation(x[12]*x[0] - 2.008*x[0] - 2.008*x[3] - 2.008*x[7] - 0.7709999999999999*x[43] - 0.6910000000000001*x[47]
        + x[14]*x[3] + x[16]*x[7] <= 0)
    m.Equation(0.6480000000000001*x[43] - 2.677*x[0] - 2.677*x[3] - 2.677*x[7] - 0.6150000000000002*x[47] + x[13]*x[0]
        + x[15]*x[3] + x[17]*x[7] <= 0)
    m.Equation(x[12]*x[1] - 1.664*x[1] - 1.664*x[4] - 1.664*x[8] - 0.33999999999999986*x[35] - 0.597*x[40]
        + x[14]*x[4] + x[16]*x[8] <= 0)
    m.Equation(1.8910000000000005*x[40] - 3.046*x[1] - 3.046*x[4] - 3.046*x[8] - 0.843*x[35] + x[13]*x[1] + x[15]*x[4]
        + x[17]*x[8] <= 0)
    m.Equation(1.496*x[38] - 1.641*x[9] - 0.4039999999999999*x[44] + 0.2549999999999999*x[45] + x[16]*x[9] <= 0)
    m.Equation(x[17]*x[9] - 3.367*x[9] - 2.461*x[38] - 0.041999999999999815*x[44] - 0.17399999999999993*x[45] <= 0)
    m.Equation(1.572*x[46] - 2.112*x[2] - 2.112*x[5] - 2.112*x[10] - 0.788*x[36] - 1.0450000000000002*x[41]
        - 0.7950000000000002*x[48] + x[12]*x[2] + x[14]*x[5] + x[16]*x[10] <= 0)
    m.Equation(2.2580000000000005*x[41] - 2.679*x[2] - 2.679*x[5] - 2.679*x[10] - 0.476*x[36]
        + 2.0400000000000005*x[46] - 0.617*x[48] + x[13]*x[2] + x[15]*x[5] + x[17]*x[10] <= 0)
    m.Equation(1.668*x[39] - 1.469*x[6] - 1.469*x[11] - 0.14500000000000002*x[37] - 0.40200000000000014*x[42]
        + x[14]*x[6] + x[16]*x[11] <= 0)
    m.Equation(0.9340000000000002*x[42] - 4.003*x[6] - 4.003*x[11] - 1.8000000000000003*x[37] - 3.097*x[39]
        + x[15]*x[6] + x[17]*x[11] <= 0)
    m.Equation(x[18] - 48.3*x[49] <= 0)
    m.Equation(x[19] - 26.548*x[50] <= 0)
    m.Equation(x[20] - 48.503*x[51] <= 0)
    m.Equation(x[21] - 37.609*x[52] <= 0)
    m.Equation(x[22] - 23.871*x[53] <= 0)
    m.Equation(x[23] - 27.193*x[54] <= 0)
    m.Equation(x[24] - 33.947*x[55] <= 0)
    m.Equation(x[25] - 47.518*x[56] <= 0)
    m.Equation(x[26] - 20.303*x[57] <= 0)
    m.Equation(x[27] - 30.42*x[58] <= 0)
    m.Equation(x[28] - 34.32*x[59] <= 0)
    m.Equation(x[29] - 32.708*x[60] <= 0)
    m.Equation(x[30] - 34.978*x[61] <= 0)
    m.Equation(x[31] - 33.416*x[62] <= 0)
    m.Equation(x[32] - 15.434*x[63] <= 0)
    m.Equation(x[33] - 26.195*x[64] <= 0)
    m.Equation(x[34] - 32.854*x[65] <= 0)
    m.Equation(x[0] - 36.06*x[66] <= 0)
    m.Equation(x[1] - 39.271*x[67] <= 0)
    m.Equation(x[2] - 101.023*x[68] <= 0)
    m.Equation(x[3] - 18.234*x[69] <= 0)
    m.Equation(x[4] - 26.835*x[70] <= 0)
    m.Equation(x[5] - 20.023*x[71] <= 0)
    m.Equation(x[6] - 108.932*x[72] <= 0)
    m.Equation(x[7] - 21.309*x[73] <= 0)
    m.Equation(x[8] - 214.976*x[74] <= 0)
    m.Equation(x[9] - 36.85*x[75] <= 0)
    m.Equation(x[10] - 25.236*x[76] <= 0)
    m.Equation(x[11] - 23.581*x[77] <= 0)
    m.Equation(x[35] - 36.074*x[78] <= 0)
    m.Equation(x[36] - 39.417*x[79] <= 0)
    m.Equation(x[37] - 27.101*x[80] <= 0)
    m.Equation(x[38] - 22.451*x[81] <= 0)
    m.Equation(x[39] - 28.254*x[82] <= 0)
    m.Equation(x[40] - 26.671*x[83] <= 0)
    m.Equation(x[41] - 29.789*x[84] <= 0)
    m.Equation(x[42] - 39.576*x[85] <= 0)
    m.Equation(x[43] - 23.641*x[86] <= 0)
    m.Equation(x[44] - 26.214*x[87] <= 0)
    m.Equation(x[45] - 25.463*x[88] <= 0)
    m.Equation(x[46] - 16.958*x[89] <= 0)
    m.Equation(x[47] - 26.584*x[90] <= 0)
    m.Equation(x[48] - 31.104*x[91] <= 0)
    m.Equation(x[18] + x[19] + x[20] + x[35] + x[36] + x[37] <= 94.851)
    m.Equation(x[21] + x[22] + x[38] + x[39] <= 40.416)
    m.Equation(x[23] + x[24] + x[25] + x[40] + x[41] + x[42] <= 69.775)
    m.Equation(x[26] + x[27] + x[43] + x[44] <= 66.499)
    m.Equation(x[28] + x[29] + x[30] + x[45] <= 98.932)
    m.Equation(x[31] + x[32] + x[46] <= 22.748)
    m.Equation(x[33] + x[34] + x[47] + x[48] <= 57.024)
    m.Equation(x[0] + x[3] + x[7] + x[43] + x[47] <= 59.987)
    m.Equation(x[1] + x[4] + x[8] + x[35] + x[40] <= 170.241)
    m.Equation(x[9] + x[38] + x[44] + x[45] <= 49.942)
    m.Equation(x[2] + x[5] + x[10] + x[36] + x[41] + x[46] + x[48] <= 116.248)
    m.Equation(x[6] + x[11] + x[37] + x[39] + x[42] <= 83.691)
    m.Equation(x[18] - x[0] - x[1] - x[2] + x[21] + x[23] + x[28] + x[31] == 0)
    m.Equation(x[19] - x[3] - x[4] - x[5] - x[6] + x[24] + x[26] + x[29] + x[33] == 0)
    m.Equation(x[20] - x[7] - x[8] - x[9] - x[10] - x[11] + x[22] + x[25] + x[27] + x[30] + x[32] + x[34] == 0)
    m.Equation(x[18] + x[21] + x[23] + x[28] + x[31] <= 115.516)
    m.Equation(x[19] + x[24] + x[26] + x[29] + x[33] <= 86.995)
    m.Equation(x[20] + x[22] + x[25] + x[27] + x[30] + x[32] + x[34] <= 151.42)
    t0 = m.Intermediate(7.732*x[18] - 12.398*x[0] - 11.984*x[1] - 12.04*x[2] - 12.398*x[3] - 11.984*x[4] - 12.04*x[5]
        - 11.501*x[6] - 12.398*x[7] - 11.984*x[8] - 11.517*x[9] - 12.04*x[10] - 11.501*x[11] + 7.732*x[19]
        + 7.732*x[20] + 6.859*x[21] + 6.859*x[22] + 5.067*x[23] + 5.067*x[24] + 5.067*x[25] + 6.861*x[26]
        + 6.861*x[27] + 6.745*x[28] + 6.745*x[29] + 6.745*x[30] + 3.775*x[31] + 3.775*x[32] + 7.534*x[33]
        + 7.534*x[34] - 4.252*x[35] - 4.307999999999999*x[36] - 3.7689999999999992*x[37]
        - 4.6579999999999995*x[38] - 4.6419999999999995*x[39] - 6.917*x[40] - 6.972999999999999*x[41]
        - 6.433999999999999*x[42] - 5.537*x[43] - 4.656*x[44] - 4.771999999999999*x[45]
        - 8.264999999999999*x[46] - 4.864*x[47] - 4.505999999999999*x[48] + 11.195*x[49] + 5.657*x[50]
        + 2.569*x[51] + 2.843*x[52] + 10.669*x[53] + 10.949*x[54] + 16.347*x[55] + 8.575*x[56]
        + 11.051*x[57] + 2.249*x[58] + 4.382*x[59] + 7.204*x[60] + 9.534*x[61] + 9.846*x[62] + 3.13*x[63]
        + 6.633*x[64] + 3.993*x[65] + 11.992*x[66] + 20.554*x[67] + 12.686*x[68] + 7.203*x[69]
        + 8.23*x[70] + 11.01*x[71] + 14.051*x[72] + 15.313*x[73] + 14.803*x[74] + 8.509*x[75]
        + 4.207*x[76] + 18.309*x[77] + 13.529*x[78] + 21.428*x[79] + 18.906*x[80] + 10.055*x[81]
        + 16.911*x[82] + 7.977*x[83] + 5.604*x[84] + 6.992*x[85])
    t1 = m.Intermediate(14.043*x[86] + 8.289*x[87] + 24.715*x[88] + 24.057*x[89] + 20.905*x[90] + 4.243*x[91])
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
