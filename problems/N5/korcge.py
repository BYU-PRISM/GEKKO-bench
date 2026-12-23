"""korcge

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  general equilibrium model of Korea
Type:         NLP, minimize
Solver size:  77 variables (0 integer), 77 equations, 0 slacks
Model:        77 variables, 77 constraints (77 equalities), 145 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints; functions: sqrt division powers; fixed variables
Reference:    -339.213028001, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       korcge.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [452.1765, 307.8561, 202.0416, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.737, 0.2911, 
        0.6625, 0, 711.6443, 930.3509, 497.4428, 657.3677, 840.05, 515.4296, 641.7037, 812.2222, 492.0307, 15.6639, 
        27.8278, 23.3988, 69.9406, 118.1287, 5.412, 657.5754, 338.7076, 1548.5192, 0.074, 0.14, 0.152, 2515.9, 
        1565.987, 948.1, 2515.9, 442.643, 767.776, 355.568, 948.1, 2.823, 9.8806, 128.4482, 0, 0, 0, 0.06, 0.06, 
        39.1744, 20.6884, 46.1511, 92.3023, 0, 58.759, 548.7478, 574.8463, 1, 0, 0, 0, 0, 256.645, 464.1656, 
        156.2598, 0, 148.4488, 10.6931, 1123.5941, 194.0449, 28.6572, 65.2754, 0, 141.1519, 61.4089, 52.893, 
        0, 159.1419, 159.1419, 0, 100.1122]
    lb = [None, None, None, 1, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, None, None, None, 0.01, 0.01, 0.01, 0.01, 0.01, 
        0.01, 0.01, 0.01, 0.01, None, None, None, None, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 
        0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 657.5754, 338.7076, 1548.5192, 0.01, 0.01, 0.01, 2515.9, 1565.987, 
        948.1, 0.01, 0.01, 0.01, 0.01, 0.01, None, None, None, None, None, None, 0.06, 0.06, 39.1744, None, None, 
        None, 0, 58.759, None, None, 1, 0, 0, 0, 0, 0.01, 0.01, 0.01, None, None, None, 0.01, None, None, None, 
        None, 141.1519, None, None, None, None, None, None, None]
    ub = [None, None, None, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, 657.5754, 338.7076, 1548.5192, None, None, None, 2515.9, 1565.987, 
        948.1, None, None, None, None, None, None, None, None, None, None, None, 0.06, 0.06, 39.1744, None, None, 
        None, 0, 58.759, None, None, 1, 0, 0, 0, 0, None, None, None, None, None, None, None, None, None, None, 
        None, 141.1519, None, None, None, None, None, None, None]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(95)]
    m.Equation(x[7] - 0.90909*(x[3]*(x[25] + 1.1)) == 0)
    m.Equation(x[8] - 0.81466*(x[3]*(x[25] + 1.22751)) == 0)
    m.Equation(x[9] - 0.92521*(x[3]*(x[25] + 1.08084)) == 0)
    m.Equation(x[19]*x[26] - x[4]*x[32] - x[7]*x[38] == 0)
    m.Equation(x[20]*x[27] - x[5]*x[33] - x[8]*x[39] == 0)
    m.Equation(x[21]*x[28] - x[6]*x[34] - x[9]*x[40] == 0)
    m.Equation(x[16]*x[29] - x[4]*x[32] - x[10]*x[35] == 0)
    m.Equation(x[17]*x[30] - x[5]*x[33] - x[11]*x[36] == 0)
    m.Equation(x[18]*x[31] - x[6]*x[34] - x[12]*x[37] == 0)
    m.Equation(x[29] - 0.61447*(x[50]**0.38258*x[51]**0.0674*x[41]**0.55002) == 0)
    m.Equation(x[30] - 1.60111*(x[52]**0.53476*x[42]**0.46524) == 0)
    m.Equation(x[31] - 0.52019*(x[53]**0.16234*x[54]**0.42326*x[43]**0.4144) == 0)
    m.Equation(x[44]*x[50] - 0.38258*(x[29]*x[22]) == 0)
    m.Equation(0.5278*(x[45]*x[51]) - 0.0674*(x[29]*x[22]) == 0)
    m.Equation(1.21879*(x[45]*x[52]) - 0.53476*(x[30]*x[23]) == 0)
    m.Equation(1.11541*(x[45]*x[53]) - 0.16234*(x[31]*x[24]) == 0)
    m.Equation(x[46]*x[54] - 0.42326*(x[31]*x[24]) == 0)
    m.Equation(x[29] - 3.85424*(0.86628*x[35]**1.5 + 0.13372*x[32]**1.5)**0.666666666666667 == 0)
    m.Equation(x[30] - 3.51886*(0.84602*x[36]**1.5 + 0.15398*x[33]**1.5)**0.666666666666667 == 0)
    m.Equation(x[31] - 3.23592*(0.82436*x[37]**1.5 + 0.17564*x[34]**1.5)**0.666666666666667 == 0)
    m.Equation(x[35]/x[32] - (0.154361176524911*x[10]/x[4])**2 == 0)
    m.Equation(x[36]/x[33] - (0.182005153542469*x[11]/x[5])**2 == 0)
    m.Equation(x[37]/x[34] - (0.213062254354893*x[12]/x[6])**2 == 0)
    m.Equation(x[26] - 1.59539*(0.2482*m.sqrt(x[38]) + 0.7518*m.sqrt(x[32]))**2 == 0)
    m.Equation(x[27]
        - 1.34652*(0.05111*x[39]**(-0.515151515151515) + 0.94889*x[33]**(-0.515151515151515))**(-1.94117647058824) == 0)
    m.Equation(x[28] - 1.01839*(1e-05*x[40]**(-1.5) + 0.99999*x[34]**(-1.5))**(-0.666666666666667) == 0)
    m.Equation(x[38]/x[32] - (0.330140994945464*x[4]/x[7])**2 == 0)
    m.Equation(x[39]/x[33] - (0.0538629345867277*x[5]/x[8])**0.66 == 0)
    m.Equation(x[40]/x[34] - (1.0000100001e-05*x[6]/x[9])**0.4 == 0)
    m.Equation(x[19]*x[0] - (0.428123 - 0.428123*x[61])*x[69] - (0.428123 - 0.428123*x[62])*x[70] == 0)
    m.Equation(x[20]*x[1] - (0.291478891 - 0.291478891*x[61])*x[69] - (0.291478891 - 0.291478891*x[62])*x[70] == 0)
    m.Equation(x[21]*x[2] - (0.191298109 - 0.191298109*x[61])*x[69] - (0.191298109 - 0.191298109*x[62])*x[70] == 0)
    m.Equation(x[69] - x[44]*x[47] - x[45]*x[48] - x[46]*x[49] - x[67]*x[3] == 0)
    m.Equation(x[70] + x[90] - x[93] - x[22]*x[29] - x[23]*x[30] - x[24]*x[31] + x[44]*x[47] + x[45]*x[48]
        + x[46]*x[49] - x[68]*x[3] == 0)
    m.Equation(x[84] - (0.090909*x[38] + 0.1853432966*x[39] + 0.0747939764*x[40])*x[3] == 0)
    m.Equation(x[93] - (0.90909*x[38] + 0.81466*x[39] + 0.92521*x[40])*x[3]*x[25] == 0)
    m.Equation(x[85] - 0.01*(x[16]*x[29]) - 0.0392*(x[17]*x[30]) - 0.05*(x[18]*x[31]) == 0)
    m.Equation(x[88] - 0.9109*(x[62]*x[70]) - 0.9109*(x[61]*x[69]) == 0)
    m.Equation(x[83] - x[89] - x[19]*x[55] - x[20]*x[56] - x[21]*x[57] == 0)
    m.Equation(x[92] - x[88] - x[89] - x[90] - x[63]*x[3] == 0)
    m.Equation(x[13]*x[64] - 0.13*x[91] + 0.13*(x[58]*x[19]) + 0.13*(x[59]*x[20]) + 0.13*(x[60]*x[21]) == 0)
    m.Equation(x[14]*x[65] - 0.29*x[91] + 0.29*(x[58]*x[19]) + 0.29*(x[59]*x[20]) + 0.29*(x[60]*x[21]) == 0)
    m.Equation(x[15]*x[66] - 0.58*x[91] + 0.58*(x[58]*x[19]) + 0.58*(x[59]*x[20]) + 0.58*(x[60]*x[21]) == 0)
    m.Equation(x[10] - x[3] == 0)
    m.Equation(x[11] - x[3] == 0)
    m.Equation(x[12] - x[3] == 0)
    m.Equation(0.99*x[16] - 0.12591*x[19] - 0.10353*x[20] - 0.02358*x[21] - x[22] == 0)
    m.Equation(0.9608*x[17] - 0.19834*x[19] - 0.35524*x[20] - 0.11608*x[21] - x[23] == 0)
    m.Equation(0.95*x[18] - 0.01407*x[19] - 0.18954*x[20] - 0.0839*x[21] - x[24] == 0)
    m.Equation(x[13] - 0.93076*x[20] - 0.06924*x[21] == 0)
    m.Equation(x[14] - 0.93774*x[20] - 0.06226*x[21] == 0)
    m.Equation(x[15] - 0.9308*x[20] - 0.0692*x[21] == 0)
    m.Equation(x[71] - 0.33263*x[19] - 0.43486*x[20] - 0.23251*x[21] == 0)
    m.Equation(x[50] - x[47] + x[73] + x[75] == 0)
    m.Equation(x[51] - x[48] + x[52] + x[53] == 0)
    m.Equation(x[54] - x[49] + x[72] + x[74] == 0)
    m.Equation(x[76] - 0.12591*x[29] - 0.19834*x[30] - 0.01407*x[31] == 0)
    m.Equation(x[77] - 0.10353*x[29] - 0.35524*x[30] - 0.18954*x[31] == 0)
    m.Equation(x[78] - 0.02358*x[29] - 0.11608*x[30] - 0.0839*x[31] == 0)
    m.Equation(x[58] == 0)
    m.Equation(x[59] == 0)
    m.Equation(x[60] == 0)
    m.Equation(x[82] - x[69] - x[70] == 0)
    m.Equation(x[94] - 0.0891*x[69] - 0.0891*x[70] == 0)
    m.Equation(x[55] - 0.02*x[87] == 0)
    m.Equation(x[56] - 0.07*x[87] == 0)
    m.Equation(x[57] - 0.91*x[87] == 0)
    m.Equation(x[83] - x[84] - x[85] + x[86] - x[94] == 0)
    m.Equation(x[86] == 0)
    m.Equation(x[90] == 0)
    m.Equation(x[79] == 0)
    m.Equation(x[80] - 0.93076*x[64] - 0.93774*x[65] - 0.9308*x[66] == 0)
    m.Equation(x[81] - 0.06924*x[64] - 0.06226*x[65] - 0.0692*x[66] == 0)
    m.Equation(0.90909*x[38] - x[35] - x[36] - x[37] + 0.81466*x[39] + 0.92521*x[40] - x[63] - x[67] - x[68] == 0)
    m.Equation(x[26] - x[0] - x[55] - x[58] - x[76] - x[79] == 0)
    m.Equation(x[27] - x[1] - x[56] - x[59] - x[77] - x[80] == 0)
    m.Equation(x[28] - x[2] - x[57] - x[60] - x[78] - x[81] == 0)
    m.Minimize(-(x[0]**0.47*x[1]**0.31999*x[2]**0.21001))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
