"""gastrans

Set:          X2, MINLPLib
Application:  Gas Transmission
Type:         MINLP, minimize
Solver size:  188 variables (21 integer), 149 equations, 87 slacks
Model:        101 variables, 149 constraints (62 equalities), 373 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; fixed variables; wide
              coefficient range (4e+06)
Reference:    89.08584, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       gastrans.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x0 = [5.45594117499038, 3.49005882500962, 8.46373378118172, 8.88226621881828, 13.428, 4.8, 0.766, -4.49, 8.938, 
        22.012, 0, 18.1380867287228, 3.87391327127718, 12.1798336524591, 3.44716634754093, 13.486, 11.366, 12.566, 
        22.464, 15.616, 2.141, 2.141, 2.141, 1.919, 0, 0, -75.3049979497412, -68.3754533453309, 6.90403568495296, 
        0, 0, 10.0403890555214, 0, 19.0338757369553, 6.17166731394037, 8.7272279190673, 1.6114349200345, 0, 0, 
        0, 0, -14.7474499350948, 0, 1.46180871006652, -4.68001962388774, 0, -4.034, -0.222, 0, -15.616, -3.918, 
        0, -5.256, -6.385, 0, -6.848, -2.12, -1.919, 0, 0, 20.344, 0, 0, 8.946, 0, 0, 900, 0, 0, 2500, 900, 0, 
        900, 900, 900, 0, 0, 625, 0, 0, 2500, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0]
    lb = [None, None, None, None, None, None, None, None, None, 0, 0, None, None, None, None, None, None, None, 
        None, None, None, 0, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, 0, None, None, 0, None, None, 0, None, None, 0, 
        None, None, None, 0, 0, 20.344, 0, 0, 8.87, 0, 0, 900, 0, 0, 2500, 900, 0, 900, 900, 0, 0, 0, 625, 0, 
        0, 2500, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ub = [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, None, None, None, None, None, None, None, None, 1.2, -4.034, -0.222, 0, -15.616, -3.918, 
        8.4, -5.256, -6.385, 4.8, -6.848, -2.12, -1.919, 0.96, 0, 22.012, 0, 0, 11.594, 0, 4382.44, 6400, 4382.44, 
        4382.44, 4382.44, 6400, 5929, 6400, 4382.44, 5929, 4382.44, 4382.44, 4382.44, 4382.44, 3969, 4382.44, 
        4382.44, 4382.44, 5929, 6400, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ints = {85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105}
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i], integer=integer and i in ints) for i in range(106)]
    m.Equation(8.99076279639865*x[71] - 8.99076279639865*x[83] + x[0]**2*x[24] == 0)
    m.Equation(8.99076279639865*x[71] - 8.99076279639865*x[83] + x[1]**2*x[25] == 0)
    m.Equation(5.99384186426577*x[70] - 5.99384186426577*x[71] + x[2]**2*x[26] == 0)
    m.Equation(5.99384186426577*x[70] - 5.99384186426577*x[71] + x[3]**2*x[27] == 0)
    m.Equation(1.38319427636902*x[84] - 1.38319427636902*x[70] + x[4]**2*x[28] == 0)
    m.Equation(0.0993769948466698*x[66] - 0.0993769948466698*x[74] + x[5]**2*x[29] == 0)
    m.Equation(0.147352095807131*x[72] - 0.147352095807131*x[66] + x[6]**2*x[30] == 0)
    m.Equation(0.224905830442463*x[84] - 0.224905830442463*x[72] + x[7]**2*x[31] == 0)
    m.Equation(0.653873657919902*x[78] - 0.653873657919902*x[84] + x[8]**2*x[32] == 0)
    m.Equation(1.79815255927973*x[73] - 1.79815255927973*x[68] + x[11]**2*x[33] == 0)
    m.Equation(0.0265962529480588*x[73] - 0.0265962529480588*x[68] + x[12]**2*x[34] == 0)
    m.Equation(1.43852204742378*x[82] - 1.43852204742378*x[73] + x[13]**2*x[35] == 0)
    m.Equation(0.021277002358447*x[82] - 0.021277002358447*x[73] + x[14]**2*x[36] == 0)
    m.Equation(0.856263123466538*x[76] - 0.856263123466538*x[82] + x[15]**2*x[37] == 0)
    m.Equation(0.899076279639865*x[65] - 0.899076279639865*x[76] + x[16]**2*x[38] == 0)
    m.Equation(7.19261023711892*x[78] - 7.19261023711892*x[65] + x[17]**2*x[39] == 0)
    m.Equation(3.59630511855946*x[75] - 3.59630511855946*x[78] + x[18]**2*x[40] == 0)
    m.Equation(1.43852204742378*x[69] - 1.43852204742378*x[75] + x[19]**2*x[41] == 0)
    m.Equation(0.0509935163731392*x[81] - 0.0509935163731392*x[82] + x[20]**2*x[42] == 0)
    m.Equation(0.0016882734118691*x[67] - 0.0016882734118691*x[79] + x[22]**2*x[43] == 0)
    m.Equation(0.0275751323938619*x[77] - 0.0275751323938619*x[67] + x[23]**2*x[44] == 0)
    m.Equation(7.19261023711892*x[68] - 7.19261023711892*x[80] - x[9]**2 >= 0)
    m.Equation(0.106385011792235*x[68] - 0.106385011792235*x[80] - x[10]**2 >= 0)
    m.Equation(0.00636349209089121*x[79] - 0.00636349209089121*x[81] - x[21]**2 >= 0)
    m.Equation(x[17] - x[16] - x[45] == 0)
    m.Equation(x[6] - x[5] - x[46] == 0)
    m.Equation(x[23] - x[22] - x[47] == 0)
    m.Equation(x[11] - x[9] - x[10] + x[12] - x[48] == 0)
    m.Equation(-x[19] - x[49] == 0)
    m.Equation(x[4] - x[2] - x[3] - x[50] == 0)
    m.Equation(x[2] - x[0] - x[1] + x[3] - x[51] == 0)
    m.Equation(x[7] - x[6] - x[52] == 0)
    m.Equation(x[13] - x[11] - x[12] + x[14] - x[53] == 0)
    m.Equation(x[5] - x[54] == 0)
    m.Equation(x[19] - x[18] - x[55] == 0)
    m.Equation(x[16] - x[15] - x[56] == 0)
    m.Equation(-x[23] - x[57] == 0)
    m.Equation(x[18] - x[8] - x[17] - x[58] == 0)
    m.Equation(x[22] - x[21] - x[59] == 0)
    m.Equation(x[9] + x[10] - x[60] == 0)
    m.Equation(x[21] - x[20] - x[61] == 0)
    m.Equation(x[15] - x[13] - x[14] + x[20] - x[62] == 0)
    m.Equation(x[0] + x[1] - x[63] == 0)
    m.Equation(x[8] - x[4] - x[7] - x[64] == 0)
    m.Equation(x[24] - 2*x[85] == -1)
    m.Equation(x[25] - 2*x[86] == -1)
    m.Equation(x[26] - 2*x[87] == -1)
    m.Equation(x[27] - 2*x[88] == -1)
    m.Equation(x[28] - 2*x[89] == -1)
    m.Equation(x[29] - 2*x[90] == -1)
    m.Equation(x[30] - 2*x[91] == -1)
    m.Equation(x[31] - 2*x[92] == -1)
    m.Equation(x[32] - 2*x[93] == -1)
    m.Equation(x[33] - 2*x[94] == -1)
    m.Equation(x[34] - 2*x[95] == -1)
    m.Equation(x[35] - 2*x[96] == -1)
    m.Equation(x[36] - 2*x[97] == -1)
    m.Equation(x[37] - 2*x[98] == -1)
    m.Equation(x[38] - 2*x[99] == -1)
    m.Equation(x[39] - 2*x[100] == -1)
    m.Equation(x[40] - 2*x[101] == -1)
    m.Equation(x[41] - 2*x[102] == -1)
    m.Equation(x[42] - 2*x[103] == -1)
    m.Equation(x[43] - 2*x[104] == -1)
    m.Equation(x[44] - 2*x[105] == -1)
    m.Equation(x[83] - x[71] - 5929*x[85] >= -5929)
    m.Equation(x[83] - x[71] - 5929*x[86] >= -5929)
    m.Equation(x[71] - x[70] - 6400*x[87] >= -6400)
    m.Equation(x[71] - x[70] - 6400*x[88] >= -6400)
    m.Equation(x[70] - x[84] - 5500*x[89] >= -5500)
    m.Equation(x[74] - x[66] - 6400*x[90] >= -6400)
    m.Equation(x[66] - x[72] - 5500*x[91] >= -5500)
    m.Equation(x[72] - x[84] - 5500*x[92] >= -5500)
    m.Equation(x[84] - x[78] - 4382.44*x[93] >= -4382.44)
    m.Equation(x[68] - x[73] - 4382.44*x[94] >= -4382.44)
    m.Equation(x[68] - x[73] - 4382.44*x[95] >= -4382.44)
    m.Equation(x[73] - x[82] - 3482.44*x[96] >= -3482.44)
    m.Equation(x[73] - x[82] - 3482.44*x[97] >= -3482.44)
    m.Equation(x[82] - x[76] - 4382.44*x[98] >= -4382.44)
    m.Equation(x[76] - x[65] - 4382.44*x[99] >= -4382.44)
    m.Equation(x[65] - x[78] - 4382.44*x[100] >= -4382.44)
    m.Equation(x[78] - x[75] - 4382.44*x[101] >= -4382.44)
    m.Equation(x[75] - x[69] - 4382.44*x[102] >= -4382.44)
    m.Equation(x[82] - x[81] - 4382.44*x[103] >= -4382.44)
    m.Equation(x[79] - x[67] - 4382.44*x[104] >= -4382.44)
    m.Equation(x[67] - x[77] - 4382.44*x[105] >= -4382.44)
    m.Equation(x[83] - x[71] - 5929*x[85] <= 0)
    m.Equation(x[83] - x[71] - 5929*x[86] <= 0)
    m.Equation(x[71] - x[70] - 5029*x[87] <= 0)
    m.Equation(x[71] - x[70] - 5029*x[88] <= 0)
    m.Equation(x[70] - x[84] - 6400*x[89] <= 0)
    m.Equation(x[74] - x[66] - 5029*x[90] <= 0)
    m.Equation(x[66] - x[72] - 5500*x[91] <= 0)
    m.Equation(x[72] - x[84] - 6400*x[92] <= 0)
    m.Equation(x[84] - x[78] - 6400*x[93] <= 0)
    m.Equation(x[68] - x[73] - 3482.44*x[94] <= 0)
    m.Equation(x[68] - x[73] - 3482.44*x[95] <= 0)
    m.Equation(x[73] - x[82] - 4382.44*x[96] <= 0)
    m.Equation(x[73] - x[82] - 4382.44*x[97] <= 0)
    m.Equation(x[82] - x[76] - 4382.44*x[98] <= 0)
    m.Equation(x[76] - x[65] - 4382.44*x[99] <= 0)
    m.Equation(x[65] - x[78] - 4382.44*x[100] <= 0)
    m.Equation(x[78] - x[75] - 4382.44*x[101] <= 0)
    m.Equation(x[75] - x[69] - 1882.44*x[102] <= 0)
    m.Equation(x[82] - x[81] - 4382.44*x[103] <= 0)
    m.Equation(x[79] - x[67] - 3969*x[104] <= 0)
    m.Equation(x[67] - x[77] - 3757.44*x[105] <= 0)
    m.Equation(x[0] - 230.881425454383*x[85] >= -230.881425454383)
    m.Equation(x[1] - 230.881425454383*x[86] >= -230.881425454383)
    m.Equation(x[2] - 195.858591670881*x[87] >= -195.858591670881)
    m.Equation(x[3] - 195.858591670881*x[88] >= -195.858591670881)
    m.Equation(x[4] - 87.2213765084548*x[89] >= -87.2213765084548)
    m.Equation(x[5] - 25.2192935471771*x[90] >= -25.2192935471771)
    m.Equation(x[6] - 28.4681669051455*x[91] >= -28.4681669051455)
    m.Equation(x[7] - 35.1707558553061*x[92] >= -35.1707558553061)
    m.Equation(x[8] - 53.5309450076729*x[93] >= -53.5309450076729)
    m.Equation(x[11] - 88.7710296317997*x[94] >= -88.7710296317997)
    m.Equation(x[12] - 10.7961327691767*x[95] >= -10.7961327691767)
    m.Equation(x[13] - 70.7782927092091*x[96] >= -70.7782927092091)
    m.Equation(x[14] - 8.6078966125965*x[97] >= -8.6078966125965)
    m.Equation(x[15] - 61.2578302162646*x[98] >= -61.2578302162646)
    m.Equation(x[16] - 62.7705970255575*x[99] >= -62.7705970255575)
    m.Equation(x[17] - 177.542059263599*x[100] >= -177.542059263599)
    m.Equation(x[18] - 125.541194051115*x[101] >= -125.541194051115)
    m.Equation(x[19] - 79.3992226757409*x[102] >= -79.3992226757409)
    m.Equation(x[20] - 14.9491145521834*x[103] >= -14.9491145521834)
    m.Equation(x[22] - 2.72006561154535*x[104] >= -2.72006561154535)
    m.Equation(x[23] - 10.9930142912741*x[105] >= -10.9930142912741)
    m.Equation(x[0] - 230.881425454383*x[85] <= 0)
    m.Equation(x[1] - 230.881425454383*x[86] <= 0)
    m.Equation(x[2] - 173.61748395652*x[87] <= 0)
    m.Equation(x[3] - 173.61748395652*x[88] <= 0)
    m.Equation(x[4] - 94.0874240733678*x[89] <= 0)
    m.Equation(x[5] - 22.3554670513479*x[90] <= 0)
    m.Equation(x[6] - 28.4681669051455*x[91] <= 0)
    m.Equation(x[7] - 37.939390016601*x[92] <= 0)
    m.Equation(x[8] - 64.6899637554959*x[93] <= 0)
    m.Equation(x[11] - 79.1325369145847*x[94] <= 0)
    m.Equation(x[12] - 9.62392098452798*x[95] <= 0)
    m.Equation(x[13] - 79.3992226757409*x[96] <= 0)
    m.Equation(x[14] - 9.65635470639685*x[97] <= 0)
    m.Equation(x[15] - 61.2578302162646*x[98] <= 0)
    m.Equation(x[16] - 62.7705970255575*x[99] <= 0)
    m.Equation(x[17] - 177.542059263599*x[100] <= 0)
    m.Equation(x[18] - 125.541194051115*x[101] <= 0)
    m.Equation(x[19] - 52.0377886055166*x[102] <= 0)
    m.Equation(x[20] - 14.9491145521834*x[103] <= 0)
    m.Equation(x[22] - 2.58858207745253*x[104] <= 0)
    m.Equation(x[23] - 10.1789933422708*x[105] <= 0)
    m.Minimize(2.28*x[51] + 2.28*x[54] + 1.68*x[58] + 1.68*x[60] + 2.28*x[63])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
