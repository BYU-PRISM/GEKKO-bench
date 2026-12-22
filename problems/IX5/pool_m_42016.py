"""pool_m_42016

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  132 variables (31 integer), 73 equations, 61 slacks
Model:        71 variables, 73 constraints (12 equalities), 291 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -1086.33156954, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_m_42016.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=32.71))
    x.append(m.Var(0, lb=0, ub=20.374))
    x.append(m.Var(0, lb=0, ub=19.433))
    x.append(m.Var(0, lb=0, ub=38.025))
    x.append(m.Var(0, lb=0, ub=17.62))
    x.append(m.Var(0, lb=0, ub=33.68))
    x.append(m.Var(0, lb=0, ub=60.674))
    x.append(m.Var(0, lb=0, ub=20.851))
    x.append(m.Var(0, lb=0, ub=25.434))
    x.append(m.Var(0, lb=0, ub=25.706))
    x.append(m.Var(0, lb=0, ub=92.917))
    x.append(m.Var(3.599, lb=2.24, ub=4.958))
    x.append(m.Var(2.651, lb=0.672, ub=4.63))
    x.append(m.Var(2.614, lb=0.822, ub=4.406))
    x.append(m.Var(3.599, lb=2.24, ub=4.958))
    x.append(m.Var(2.651, lb=0.672, ub=4.63))
    x.append(m.Var(2.614, lb=0.822, ub=4.406))
    x.append(m.Var(3.599, lb=2.24, ub=4.958))
    x.append(m.Var(2.651, lb=0.672, ub=4.63))
    x.append(m.Var(2.614, lb=0.822, ub=4.406))
    x.append(m.Var(0, lb=0, ub=26.062))
    x.append(m.Var(0, lb=0, ub=39.717))
    x.append(m.Var(0, lb=0, ub=43.35))
    x.append(m.Var(0, lb=0, ub=29.498))
    x.append(m.Var(0, lb=0, ub=24.728))
    x.append(m.Var(0, lb=0, ub=24.064))
    x.append(m.Var(0, lb=0, ub=19.836))
    x.append(m.Var(0, lb=0, ub=46.608))
    x.append(m.Var(0, lb=0, ub=32.932))
    x.append(m.Var(0, lb=0, ub=38.102))
    x.append(m.Var(0, lb=0, ub=25.354))
    x.append(m.Var(0, lb=0, ub=32.014))
    x.append(m.Var(0, lb=0, ub=23.298))
    x.append(m.Var(0, lb=0, ub=15.175))
    x.append(m.Var(0, lb=0, ub=24.752))
    x.append(m.Var(0, lb=0, ub=32.522))
    x.append(m.Var(0, lb=0, ub=36.963))
    x.append(m.Var(0, lb=0, ub=29.014))
    x.append(m.Var(0, lb=0, ub=39.561))
    x.append(m.Var(0, lb=0, ub=29.18))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(31)]
    m.Equation(2.431*x[21] + 4.125*x[23] + 3.027*x[24] + 4.431*x[30] - x[11]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(4.344*x[21] + 4.2*x[23] + 0.672*x[24] + 4.63*x[30] - x[12]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(0.822*x[21] + 4.406*x[23] + 1.007*x[24] + 2.632*x[30] - x[13]*(x[0] + x[1] + x[2] + x[3]) == 0)
    m.Equation(2.431*x[22] + 3.027*x[25] + 2.24*x[27] + 4.958*x[28] - x[14]*(x[4] + x[5] + x[6] + x[7]) == 0)
    m.Equation(4.344*x[22] + 0.672*x[25] + 2.679*x[27] + 4.549*x[28] - x[15]*(x[4] + x[5] + x[6] + x[7]) == 0)
    m.Equation(0.822*x[22] + 1.007*x[25] + 1.46*x[27] + 1.754*x[28] - x[16]*(x[4] + x[5] + x[6] + x[7]) == 0)
    m.Equation(3.773*x[20] + 3.027*x[26] + 4.958*x[29] + 4.431*x[31] - x[17]*(x[8] + x[9] + x[10]) == 0)
    m.Equation(2.762*x[20] + 0.672*x[26] + 4.549*x[29] + 4.63*x[31] - x[18]*(x[8] + x[9] + x[10]) == 0)
    m.Equation(1.64*x[20] + 1.007*x[26] + 1.754*x[29] + 2.632*x[31] - x[19]*(x[8] + x[9] + x[10]) == 0)
    m.Equation(x[11]*x[0] - 3.858*x[0] - 3.858*x[4] - 0.08499999999999996*x[32] - 0.831*x[33]
        - 1.6179999999999999*x[37] + x[14]*x[4] <= 0)
    m.Equation(x[12]*x[0] - 3.609*x[0] - 3.609*x[4] - 0.847*x[32] - 2.937*x[33] - 0.9300000000000002*x[37]
        + x[15]*x[4] <= 0)
    m.Equation(x[13]*x[0] - 1.833*x[0] - 1.833*x[4] - 0.19300000000000006*x[32] - 0.8260000000000001*x[33]
        - 0.373*x[37] + x[16]*x[4] <= 0)
    m.Equation(0.7829999999999999*x[39] - 3.648*x[1] - 3.648*x[5] - 3.648*x[8] - 0.621*x[34] + x[11]*x[1] + x[14]*x[5]
        + x[17]*x[8] <= 0)
    m.Equation(1.149*x[39] - 3.481*x[1] - 3.481*x[5] - 3.481*x[8] - 2.8089999999999997*x[34] + x[12]*x[1] + x[15]*x[5]
        + x[18]*x[8] <= 0)
    m.Equation(0.7990000000000002*x[39] - 1.833*x[1] - 1.833*x[5] - 1.833*x[8] - 0.8260000000000001*x[34] + x[13]*x[1]
        + x[16]*x[5] + x[19]*x[8] <= 0)
    m.Equation(x[14]*x[6] - 3.468*x[6] - 3.468*x[9] - 0.44099999999999984*x[35] + x[17]*x[9] <= 0)
    m.Equation(x[15]*x[6] - 3.761*x[6] - 3.761*x[9] - 3.089*x[35] + x[18]*x[9] <= 0)
    m.Equation(x[16]*x[6] - 1.458*x[6] - 1.458*x[9] - 0.45100000000000007*x[35] + x[19]*x[9] <= 0)
    m.Equation(x[11]*x[2] - 2.977*x[2] - 2.977*x[7] - 0.7369999999999997*x[38] + x[14]*x[7] <= 0)
    m.Equation(x[12]*x[2] - 3.52*x[2] - 3.52*x[7] - 0.8410000000000002*x[38] + x[15]*x[7] <= 0)
    m.Equation(0.11099999999999999*x[38] - 1.349*x[2] - 1.349*x[7] + x[13]*x[2] + x[16]*x[7] <= 0)
    m.Equation(x[11]*x[3] - 3.88*x[3] - 3.88*x[10] - 0.8529999999999998*x[36] + x[17]*x[10] <= 0)
    m.Equation(x[12]*x[3] - 3.731*x[3] - 3.731*x[10] - 3.0589999999999997*x[36] + x[18]*x[10] <= 0)
    m.Equation(x[13]*x[3] - 1.89*x[3] - 1.89*x[10] - 0.883*x[36] + x[19]*x[10] <= 0)
    m.Equation(x[20] - 26.062*x[40] <= 0)
    m.Equation(x[21] - 39.717*x[41] <= 0)
    m.Equation(x[22] - 43.35*x[42] <= 0)
    m.Equation(x[23] - 29.498*x[43] <= 0)
    m.Equation(x[24] - 24.728*x[44] <= 0)
    m.Equation(x[25] - 24.064*x[45] <= 0)
    m.Equation(x[26] - 19.836*x[46] <= 0)
    m.Equation(x[27] - 46.608*x[47] <= 0)
    m.Equation(x[28] - 32.932*x[48] <= 0)
    m.Equation(x[29] - 38.102*x[49] <= 0)
    m.Equation(x[30] - 25.354*x[50] <= 0)
    m.Equation(x[31] - 32.014*x[51] <= 0)
    m.Equation(x[0] - 32.71*x[52] <= 0)
    m.Equation(x[1] - 20.374*x[53] <= 0)
    m.Equation(x[2] - 19.433*x[54] <= 0)
    m.Equation(x[3] - 38.025*x[55] <= 0)
    m.Equation(x[4] - 17.62*x[56] <= 0)
    m.Equation(x[5] - 33.68*x[57] <= 0)
    m.Equation(x[6] - 60.674*x[58] <= 0)
    m.Equation(x[7] - 20.851*x[59] <= 0)
    m.Equation(x[8] - 25.434*x[60] <= 0)
    m.Equation(x[9] - 25.706*x[61] <= 0)
    m.Equation(x[10] - 92.917*x[62] <= 0)
    m.Equation(x[32] - 23.298*x[63] <= 0)
    m.Equation(x[33] - 15.175*x[64] <= 0)
    m.Equation(x[34] - 24.752*x[65] <= 0)
    m.Equation(x[35] - 32.522*x[66] <= 0)
    m.Equation(x[36] - 36.963*x[67] <= 0)
    m.Equation(x[37] - 29.014*x[68] <= 0)
    m.Equation(x[38] - 39.561*x[69] <= 0)
    m.Equation(x[39] - 29.18*x[70] <= 0)
    m.Equation(x[20] + x[32] <= 18.219)
    m.Equation(x[21] + x[22] <= 54.048)
    m.Equation(x[23] <= 11.865)
    m.Equation(x[24] + x[25] + x[26] + x[33] + x[34] + x[35] + x[36] <= 43.401)
    m.Equation(x[27] + x[37] + x[38] <= 42.675)
    m.Equation(x[28] + x[29] <= 49.836)
    m.Equation(x[30] + x[31] + x[39] <= 31.46)
    m.Equation(x[0] + x[4] + x[32] + x[33] + x[37] <= 15.046)
    m.Equation(x[1] + x[5] + x[8] + x[34] + x[39] <= 35.358)
    m.Equation(x[6] + x[9] + x[35] <= 71.082)
    m.Equation(x[2] + x[7] + x[38] <= 29.963)
    m.Equation(x[3] + x[10] + x[36] <= 89.837)
    m.Equation(x[21] - x[0] - x[1] - x[2] - x[3] + x[23] + x[24] + x[30] == 0)
    m.Equation(x[22] - x[4] - x[5] - x[6] - x[7] + x[25] + x[27] + x[28] == 0)
    m.Equation(x[20] - x[8] - x[9] - x[10] + x[26] + x[29] + x[31] == 0)
    m.Equation(x[21] + x[23] + x[24] + x[30] <= 37.742)
    m.Equation(x[22] + x[25] + x[27] + x[28] <= 90.518)
    m.Equation(x[20] + x[26] + x[29] + x[31] <= 69.617)
    m.Minimize(6.459*x[20] - 10.591*x[0] - 10.235*x[1] - 11.612*x[2] - 11.502*x[3] - 10.591*x[4] - 10.235*x[5]
        - 11.738*x[6] - 11.612*x[7] - 10.235*x[8] - 11.738*x[9] - 11.502*x[10] + 6.805*x[21] + 6.805*x[22]
        + 3.669*x[23] + 7.687*x[24] + 7.687*x[25] + 7.687*x[26] + 6.781*x[27] + 4.476*x[28] + 4.476*x[29]
        + 4.262*x[30] + 4.262*x[31] - 4.132*x[32] - 2.903999999999999*x[33] - 2.547999999999999*x[34]
        - 4.050999999999999*x[35] - 3.8150000000000004*x[36] - 3.8099999999999996*x[37] - 4.831*x[38]
        - 5.973*x[39] + 21.101*x[40] + 6.466*x[41] + 23.767*x[42] + 19.952*x[43] + 19.391*x[44]
        + 12.95*x[45] + 22.349*x[46] + 9.773*x[47] + 23.157*x[48] + 9.282*x[49] + 5.231*x[50]
        + 10.062*x[51] + 23.282*x[52] + 11.413*x[53] + 12.734*x[54] + 18.677*x[55] + 24.319*x[56]
        + 2.374*x[57] + 4.486*x[58] + 5.472*x[59] + 7.141*x[60] + 18.634*x[61] + 9.207*x[62]
        + 15.548*x[63] + 9.214*x[64] + 3.127*x[65] + 7.684*x[66] + 3.64*x[67] + 18.059*x[68]
        + 22.178*x[69] + 13.681*x[70])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
