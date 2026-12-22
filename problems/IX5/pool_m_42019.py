"""pool_m_42019

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  144 variables (35 integer), 77 equations, 65 slacks
Model:        79 variables, 77 constraints (12 equalities), 325 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1453.27164204, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42019.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=111.282))
    x.append(m.Var(0, lb=0, ub=23.692))
    x.append(m.Var(0, lb=0, ub=32.373))
    x.append(m.Var(0, lb=0, ub=86.116))
    x.append(m.Var(0, lb=0, ub=27.692))
    x.append(m.Var(0, lb=0, ub=28.756))
    x.append(m.Var(0, lb=0, ub=28.618))
    x.append(m.Var(0, lb=0, ub=26.946))
    x.append(m.Var(0, lb=0, ub=21.625))
    x.append(m.Var(0, lb=0, ub=28.297))
    x.append(m.Var(2.7435, lb=0.516, ub=4.971))
    x.append(m.Var(2.9835000000000003, lb=1.179, ub=4.788))
    x.append(m.Var(2.343, lb=0.632, ub=4.054))
    x.append(m.Var(2.7435, lb=0.516, ub=4.971))
    x.append(m.Var(2.9835000000000003, lb=1.179, ub=4.788))
    x.append(m.Var(2.343, lb=0.632, ub=4.054))
    x.append(m.Var(2.7435, lb=0.516, ub=4.971))
    x.append(m.Var(2.9835000000000003, lb=1.179, ub=4.788))
    x.append(m.Var(2.343, lb=0.632, ub=4.054))
    x.append(m.Var(0, lb=0, ub=25.97))
    x.append(m.Var(0, lb=0, ub=28.701))
    x.append(m.Var(0, lb=0, ub=29.713))
    x.append(m.Var(0, lb=0, ub=19.952))
    x.append(m.Var(0, lb=0, ub=37.938))
    x.append(m.Var(0, lb=0, ub=35.069))
    x.append(m.Var(0, lb=0, ub=17.319))
    x.append(m.Var(0, lb=0, ub=37.442))
    x.append(m.Var(0, lb=0, ub=19.856))
    x.append(m.Var(0, lb=0, ub=22.882))
    x.append(m.Var(0, lb=0, ub=24.266))
    x.append(m.Var(0, lb=0, ub=23.861))
    x.append(m.Var(0, lb=0, ub=27.76))
    x.append(m.Var(0, lb=0, ub=36.365))
    x.append(m.Var(0, lb=0, ub=22.432))
    x.append(m.Var(0, lb=0, ub=37.293))
    x.append(m.Var(0, lb=0, ub=29.376))
    x.append(m.Var(0, lb=0, ub=43.347))
    x.append(m.Var(0, lb=0, ub=37.276))
    x.append(m.Var(0, lb=0, ub=42.487))
    x.append(m.Var(0, lb=0, ub=22.092))
    x.append(m.Var(0, lb=0, ub=33.001))
    x.append(m.Var(0, lb=0, ub=40.146))
    x.append(m.Var(0, lb=0, ub=32.249))
    x.append(m.Var(0, lb=0, ub=23.78))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(35)]
    m.Equation(3.878*x[34] + 2.651*x[35] + 0.516*x[37] + 2.502*x[41] + 0.681*x[42] - x[10]*(x[0] + x[1]) == 0)
    m.Equation(1.179*x[34] + 1.878*x[35] + 3.189*x[37] + 3.497*x[41] + 3.901*x[42] - x[11]*(x[0] + x[1]) == 0)
    m.Equation(1.351*x[34] + 4.054*x[35] + 1.948*x[37] + 2.356*x[41] + 0.632*x[42] - x[12]*(x[0] + x[1]) == 0)
    m.Equation(0.516*x[38] + 2.031*x[39] + 0.681*x[43] - x[13]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(3.189*x[38] + 4.788*x[39] + 3.901*x[43] - x[14]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(1.948*x[38] + 3.337*x[39] + 0.632*x[43] - x[15]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(2.651*x[36] + 2.031*x[40] - x[16]*(x[5] + x[6] + x[7] + x[8] + x[9]) == 0)
    m.Equation(1.878*x[36] + 4.788*x[40] - x[17]*(x[5] + x[6] + x[7] + x[8] + x[9]) == 0)
    m.Equation(4.054*x[36] + 3.337*x[40] - x[18]*(x[5] + x[6] + x[7] + x[8] + x[9]) == 0)
    m.Equation(2.164*x[30] - 2.807*x[5] - 0.7759999999999998*x[27] - 0.30500000000000016*x[32] + x[16]*x[5] <= 0)
    m.Equation(0.5880000000000001*x[27] - 4.2*x[5] - 1.46*x[30] - 0.7030000000000003*x[32] + x[17]*x[5] <= 0)
    m.Equation(0.3310000000000004*x[27] - 3.006*x[5] - 1.5899999999999999*x[30] - 0.6499999999999999*x[32]
        + x[18]*x[5] <= 0)
    m.Equation(1.576*x[19] - 2.302*x[0] - 2.302*x[2] - 2.302*x[6] - 1.786*x[25] - 0.2709999999999999*x[28]
        + 2.669*x[31] + x[10]*x[0] + x[13]*x[2] + x[16]*x[6] <= 0)
    m.Equation(0.31499999999999995*x[25] - 2.874*x[0] - 2.874*x[2] - 2.874*x[6] - 1.695*x[19]
        + 1.9140000000000001*x[28] - 0.1339999999999999*x[31] + x[11]*x[0] + x[14]*x[2] + x[17]*x[6] <= 0)
    m.Equation(0.5490000000000004*x[28] - 2.788*x[0] - 2.788*x[2] - 2.788*x[6] - 1.4369999999999998*x[19]
        - 0.8399999999999999*x[25] - 1.3719999999999999*x[31] + x[12]*x[0] + x[15]*x[2] + x[18]*x[6] <= 0)
    m.Equation(2.427*x[20] - 1.451*x[3] - 1.451*x[7] + 0.5800000000000001*x[29] + x[13]*x[3] + x[16]*x[7] <= 0)
    m.Equation(1.1380000000000003*x[29] - 3.65*x[3] - 3.65*x[7] - 2.471*x[20] + x[14]*x[3] + x[17]*x[7] <= 0)
    m.Equation(1.4190000000000003*x[29] - 1.918*x[3] - 1.918*x[7] - 0.567*x[20] + x[15]*x[3] + x[18]*x[7] <= 0)
    m.Equation(1.1260000000000003*x[21] - 2.752*x[1] - 2.752*x[8] - 0.10099999999999998*x[23] + x[10]*x[1]
        + x[16]*x[8] <= 0)
    m.Equation(x[11]*x[1] - 2.566*x[1] - 2.566*x[8] - 1.3869999999999998*x[21] - 0.688*x[23] + x[17]*x[8] <= 0)
    m.Equation(1.2300000000000004*x[23] - 2.824*x[1] - 2.824*x[8] - 1.4729999999999999*x[21] + x[12]*x[1] + x[18]*x[8] <= 0)
    m.Equation(1.475*x[22] - 2.403*x[4] - 2.403*x[9] + 0.24799999999999978*x[24] - 1.887*x[26]
        + 0.09899999999999975*x[33] + x[13]*x[4] + x[16]*x[9] <= 0)
    m.Equation(0.22999999999999998*x[26] - 2.959*x[4] - 2.959*x[9] - 1.78*x[22] - 1.0810000000000002*x[24]
        + 0.5379999999999998*x[33] + x[14]*x[4] + x[17]*x[9] <= 0)
    m.Equation(1.959*x[24] - 2.095*x[4] - 2.095*x[9] - 0.7440000000000002*x[22] - 0.14700000000000024*x[26]
        + 0.2609999999999997*x[33] + x[15]*x[4] + x[18]*x[9] <= 0)
    m.Equation(x[34] - 37.293*x[44] <= 0)
    m.Equation(x[35] - 29.376*x[45] <= 0)
    m.Equation(x[36] - 43.347*x[46] <= 0)
    m.Equation(x[37] - 37.276*x[47] <= 0)
    m.Equation(x[38] - 42.487*x[48] <= 0)
    m.Equation(x[39] - 22.092*x[49] <= 0)
    m.Equation(x[40] - 33.001*x[50] <= 0)
    m.Equation(x[41] - 40.146*x[51] <= 0)
    m.Equation(x[42] - 32.249*x[52] <= 0)
    m.Equation(x[43] - 23.78*x[53] <= 0)
    m.Equation(x[0] - 111.282*x[54] <= 0)
    m.Equation(x[1] - 23.692*x[55] <= 0)
    m.Equation(x[2] - 32.373*x[56] <= 0)
    m.Equation(x[3] - 86.116*x[57] <= 0)
    m.Equation(x[4] - 27.692*x[58] <= 0)
    m.Equation(x[5] - 28.756*x[59] <= 0)
    m.Equation(x[6] - 28.618*x[60] <= 0)
    m.Equation(x[7] - 26.946*x[61] <= 0)
    m.Equation(x[8] - 21.625*x[62] <= 0)
    m.Equation(x[9] - 28.297*x[63] <= 0)
    m.Equation(x[19] - 25.97*x[64] <= 0)
    m.Equation(x[20] - 28.701*x[65] <= 0)
    m.Equation(x[21] - 29.713*x[66] <= 0)
    m.Equation(x[22] - 19.952*x[67] <= 0)
    m.Equation(x[23] - 37.938*x[68] <= 0)
    m.Equation(x[24] - 35.069*x[69] <= 0)
    m.Equation(x[25] - 17.319*x[70] <= 0)
    m.Equation(x[26] - 37.442*x[71] <= 0)
    m.Equation(x[27] - 19.856*x[72] <= 0)
    m.Equation(x[28] - 22.882*x[73] <= 0)
    m.Equation(x[29] - 24.266*x[74] <= 0)
    m.Equation(x[30] - 23.861*x[75] <= 0)
    m.Equation(x[31] - 27.76*x[76] <= 0)
    m.Equation(x[32] - 36.365*x[77] <= 0)
    m.Equation(x[33] - 22.432*x[78] <= 0)
    m.Equation(x[19] + x[20] + x[21] + x[22] + x[34] <= 64.362)
    m.Equation(x[23] + x[24] + x[35] + x[36] <= 71.734)
    m.Equation(x[25] + x[26] + x[37] + x[38] <= 64.645)
    m.Equation(x[27] + x[28] + x[29] + x[39] + x[40] <= 61.458)
    m.Equation(x[30] + x[31] <= 10.001)
    m.Equation(x[32] + x[33] + x[41] <= 39.089)
    m.Equation(x[42] + x[43] <= 24.8)
    m.Equation(x[5] + x[27] + x[30] + x[32] <= 26.083)
    m.Equation(x[0] + x[2] + x[6] + x[19] + x[25] + x[28] + x[31] <= 147.376)
    m.Equation(x[3] + x[7] + x[20] + x[29] <= 80.169)
    m.Equation(x[1] + x[8] + x[21] + x[23] <= 55.817)
    m.Equation(x[4] + x[9] + x[22] + x[24] + x[26] + x[33] <= 22.056)
    m.Equation(x[34] - x[0] - x[1] + x[35] + x[37] + x[41] + x[42] == 0)
    m.Equation(x[38] - x[2] - x[3] - x[4] + x[39] + x[43] == 0)
    m.Equation(x[36] - x[5] - x[6] - x[7] - x[8] - x[9] + x[40] == 0)
    m.Equation(x[34] + x[35] + x[37] + x[41] + x[42] <= 117.993)
    m.Equation(x[38] + x[39] + x[43] <= 57.545)
    m.Equation(x[36] + x[40] <= 50.345)
    m.Minimize(6.681*x[34] - 11.929*x[0] - 11.821*x[1] - 11.929*x[2] - 13.024*x[3] - 12.736*x[4] - 10.096*x[5]
        - 11.929*x[6] - 13.024*x[7] - 11.821*x[8] - 12.736*x[9] - 5.248*x[19] - 6.342999999999999*x[20]
        - 5.14*x[21] - 6.055000000000001*x[22] - 6.045999999999999*x[23] - 6.961*x[24]
        - 4.696000000000001*x[25] - 5.503000000000001*x[26] - 4.861*x[27] - 6.694*x[28]
        - 7.788999999999999*x[29] - 4.226*x[30] - 6.059*x[31] - 4.081*x[32] - 6.721000000000001*x[33]
        + 5.775*x[35] + 5.775*x[36] + 7.233*x[37] + 7.233*x[38] + 5.235*x[39] + 5.235*x[40] + 6.015*x[41]
        + 7.558*x[42] + 7.558*x[43] + 22.423*x[44] + 16.859*x[45] + 18.243*x[46] + 11.982*x[47]
        + 20.529*x[48] + 10.629*x[49] + 20.645*x[50] + 8.028*x[51] + 16.542*x[52] + 12.532*x[53]
        + 22.589*x[54] + 21.49*x[55] + 18.003*x[56] + 9.607*x[57] + 17.908*x[58] + 6.316*x[59]
        + 7.762*x[60] + 6.418*x[61] + 14.875*x[62] + 16.721*x[63] + 23.045*x[64] + 16.911*x[65]
        + 3.115*x[66] + 18.009*x[67] + 18.646*x[68] + 15.484*x[69] + 14.706*x[70] + 23.894*x[71]
        + 2.737*x[72] + 16.947*x[73] + 2.705*x[74] + 4.41*x[75] + 6.238*x[76] + 3.196*x[77] + 9.877*x[78])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
