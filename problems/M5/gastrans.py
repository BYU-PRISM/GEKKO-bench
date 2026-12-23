"""gastrans

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MINLP, minimize
Solver size:  158 variables (15 integer), 125 equations, 69 slacks
Model:        89 variables, 125 constraints (56 equalities), 308 linear or quadratic nonzeros
Features:     convexity not established; mixed binary; quadratic constraints; nonlinear constraints; wide
              coefficient range (4e+06)
Reference:    89.0858387786, optimal (SCIP on the source file)
Checked:      model equals the source; solver point violates the source model by more than 1e-5
Source:       gastrans.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x0 = [5.45594117499038, 3.49005882500962, 8.46373378118172, 8.88226621881828, 13.428, 4.8, 0.766, -4.49, 8.938, 
        22.012, 0, 18.1380867287228, 3.87391327127718, 12.1798336524591, 3.44716634754093, 13.486, 11.366, 12.566, 
        22.464, 15.616, 2.141, 2.141, 2.141, 1.919, 0, 0, -75.3049979497412, -68.3754533453309, 6.90403568495296, 
        0, 0, 0, 19.0338757369553, 6.17166731394037, 8.7272279190673, 1.6114349200345, 0, 0, 0, 0, -4.034, -0.222, 
        -15.616, -3.918, 0, -5.256, -6.385, 0, -6.848, -2.12, -1.919, 0, 20.344, 8.946, 0, 900, 0, 0, 2500, 900, 
        0, 900, 900, 900, 0, 0, 625, 0, 0, 2500, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    lb = [None, None, None, None, None, None, None, -35.1707558553061, None, 0, 0, None, None, None, None, None, 
        None, None, 0, 0, 0, 0, 0, 0, None, None, None, None, None, None, None, None, None, None, None, None, 
        None, None, None, 0, None, None, None, None, 0, None, None, 0, None, None, None, 0, 20.344, 8.87, 0, 
        900, 0, 0, 2500, 900, 0, 900, 900, 0, 0, 0, 625, 0, 0, 2500, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0]
    ub = [None, None, None, None, None, None, None, 0, None, None, None, None, None, None, None, None, None, None, 
        125.541194051115, 52.0377886055166, 14.9491145521834, None, 2.58858207745253, 10.1789933422708, None, 
        None, None, None, None, None, None, None, None, None, None, None, None, None, None, 1.2, -4.034, -0.222, 
        -15.616, -3.918, 8.4, -5.256, -6.385, 4.8, -6.848, -2.12, -1.919, 0.96, 22.012, 11.594, 4382.44, 6400, 
        4382.44, 4382.44, 4382.44, 6400, 5929, 6400, 4382.44, 5929, 4382.44, 4382.44, 4382.44, 4382.44, 3969, 
        4382.44, 4382.44, 4382.44, 5929, 6400, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ints = {74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88}
    x = [m.Var(x0[i], lb=lb[i], ub=ub[i], integer=integer and i in ints) for i in range(89)]
    m.Equation(8.99076279639865*x[60] - 8.99076279639865*x[72] + x[24]*x[0]**2 == 0)
    m.Equation(8.99076279639865*x[60] - 8.99076279639865*x[72] + x[25]*x[1]**2 == 0)
    m.Equation(5.99384186426577*x[59] - 5.99384186426577*x[60] + x[26]*x[2]**2 == 0)
    m.Equation(5.99384186426577*x[59] - 5.99384186426577*x[60] + x[27]*x[3]**2 == 0)
    m.Equation(1.38319427636902*x[73] - 1.38319427636902*x[59] + x[28]*x[4]**2 == 0)
    m.Equation(0.0993769948466698*x[55] - 0.0993769948466698*x[63] + x[29]*x[5]**2 == 0)
    m.Equation(0.147352095807131*x[61] - 0.147352095807131*x[55] + x[30]*x[6]**2 == 0)
    m.Equation(0.224905830442463*x[73] - 0.224905830442463*x[61] - x[7]**2 == 0)
    m.Equation(0.653873657919902*x[67] - 0.653873657919902*x[73] + x[31]*x[8]**2 == 0)
    m.Equation(1.79815255927973*x[62] - 1.79815255927973*x[57] + x[32]*x[11]**2 == 0)
    m.Equation(0.0265962529480588*x[62] - 0.0265962529480588*x[57] + x[33]*x[12]**2 == 0)
    m.Equation(1.43852204742378*x[71] - 1.43852204742378*x[62] + x[34]*x[13]**2 == 0)
    m.Equation(0.021277002358447*x[71] - 0.021277002358447*x[62] + x[35]*x[14]**2 == 0)
    m.Equation(0.856263123466538*x[65] - 0.856263123466538*x[71] + x[36]*x[15]**2 == 0)
    m.Equation(0.899076279639865*x[54] - 0.899076279639865*x[65] + x[37]*x[16]**2 == 0)
    m.Equation(7.19261023711892*x[67] - 7.19261023711892*x[54] + x[38]*x[17]**2 == 0)
    m.Equation(3.59630511855946*x[64] - 3.59630511855946*x[67] + x[18]**2 == 0)
    m.Equation(1.43852204742378*x[58] - 1.43852204742378*x[64] + x[19]**2 == 0)
    m.Equation(0.0509935163731392*x[70] - 0.0509935163731392*x[71] + x[20]**2 == 0)
    m.Equation(0.0016882734118691*x[56] - 0.0016882734118691*x[68] + x[22]**2 == 0)
    m.Equation(0.0275751323938619*x[66] - 0.0275751323938619*x[56] + x[23]**2 == 0)
    m.Equation(7.19261023711892*x[57] - 7.19261023711892*x[69] - x[9]**2 >= 0)
    m.Equation(0.106385011792235*x[57] - 0.106385011792235*x[69] - x[10]**2 >= 0)
    m.Equation(0.00636349209089121*x[68] - 0.00636349209089121*x[70] - x[21]**2 >= 0)
    m.Equation(x[17] - x[16] - x[39] == 0)
    m.Equation(x[6] - x[5] - x[40] == 0)
    m.Equation(x[23] - x[22] - x[41] == 0)
    m.Equation(x[11] - x[9] - x[10] + x[12] == 0)
    m.Equation(-x[19] - x[42] == 0)
    m.Equation(x[4] - x[2] - x[3] - x[43] == 0)
    m.Equation(x[2] - x[0] - x[1] + x[3] - x[44] == 0)
    m.Equation(x[7] - x[6] - x[45] == 0)
    m.Equation(x[13] - x[11] - x[12] + x[14] - x[46] == 0)
    m.Equation(x[5] - x[47] == 0)
    m.Equation(x[19] - x[18] - x[48] == 0)
    m.Equation(x[16] - x[15] - x[49] == 0)
    m.Equation(-x[23] - x[50] == 0)
    m.Equation(x[18] - x[8] - x[17] - x[51] == 0)
    m.Equation(x[22] - x[21] == 0)
    m.Equation(x[9] + x[10] - x[52] == 0)
    m.Equation(x[21] - x[20] == 0)
    m.Equation(x[15] - x[13] - x[14] + x[20] == 0)
    m.Equation(x[0] + x[1] - x[53] == 0)
    m.Equation(x[8] - x[4] - x[7] == 0)
    m.Equation(x[24] - 2*x[74] == -1)
    m.Equation(x[25] - 2*x[75] == -1)
    m.Equation(x[26] - 2*x[76] == -1)
    m.Equation(x[27] - 2*x[77] == -1)
    m.Equation(x[28] - 2*x[78] == -1)
    m.Equation(x[29] - 2*x[79] == -1)
    m.Equation(x[30] - 2*x[80] == -1)
    m.Equation(x[31] - 2*x[81] == -1)
    m.Equation(x[32] - 2*x[82] == -1)
    m.Equation(x[33] - 2*x[83] == -1)
    m.Equation(x[34] - 2*x[84] == -1)
    m.Equation(x[35] - 2*x[85] == -1)
    m.Equation(x[36] - 2*x[86] == -1)
    m.Equation(x[37] - 2*x[87] == -1)
    m.Equation(x[38] - 2*x[88] == -1)
    m.Equation(x[72] - x[60] - 5929*x[74] >= -5929)
    m.Equation(x[72] - x[60] - 5929*x[75] >= -5929)
    m.Equation(x[60] - x[59] - 6400*x[76] >= -6400)
    m.Equation(x[60] - x[59] - 6400*x[77] >= -6400)
    m.Equation(x[59] - x[73] - 5500*x[78] >= -5500)
    m.Equation(x[63] - x[55] - 6400*x[79] >= -6400)
    m.Equation(x[55] - x[61] - 5500*x[80] >= -5500)
    m.Equation(x[73] - x[67] - 4382.44*x[81] >= -4382.44)
    m.Equation(x[57] - x[62] - 4382.44*x[82] >= -4382.44)
    m.Equation(x[57] - x[62] - 4382.44*x[83] >= -4382.44)
    m.Equation(x[62] - x[71] - 3482.44*x[84] >= -3482.44)
    m.Equation(x[62] - x[71] - 3482.44*x[85] >= -3482.44)
    m.Equation(x[71] - x[65] - 4382.44*x[86] >= -4382.44)
    m.Equation(x[65] - x[54] - 4382.44*x[87] >= -4382.44)
    m.Equation(x[54] - x[67] - 4382.44*x[88] >= -4382.44)
    m.Equation(x[67] - x[64] >= 0)
    m.Equation(x[64] - x[58] >= 0)
    m.Equation(x[71] - x[70] >= 0)
    m.Equation(x[68] - x[56] >= 0)
    m.Equation(x[56] - x[66] >= 0)
    m.Equation(x[72] - x[60] - 5929*x[74] <= 0)
    m.Equation(x[72] - x[60] - 5929*x[75] <= 0)
    m.Equation(x[60] - x[59] - 5029*x[76] <= 0)
    m.Equation(x[60] - x[59] - 5029*x[77] <= 0)
    m.Equation(x[59] - x[73] - 6400*x[78] <= 0)
    m.Equation(x[63] - x[55] - 5029*x[79] <= 0)
    m.Equation(x[55] - x[61] - 5500*x[80] <= 0)
    m.Equation(x[61] - x[73] <= 0)
    m.Equation(x[73] - x[67] - 6400*x[81] <= 0)
    m.Equation(x[57] - x[62] - 3482.44*x[82] <= 0)
    m.Equation(x[57] - x[62] - 3482.44*x[83] <= 0)
    m.Equation(x[62] - x[71] - 4382.44*x[84] <= 0)
    m.Equation(x[62] - x[71] - 4382.44*x[85] <= 0)
    m.Equation(x[71] - x[65] - 4382.44*x[86] <= 0)
    m.Equation(x[65] - x[54] - 4382.44*x[87] <= 0)
    m.Equation(x[54] - x[67] - 4382.44*x[88] <= 0)
    m.Equation(x[0] - 230.881425454383*x[74] >= -230.881425454383)
    m.Equation(x[1] - 230.881425454383*x[75] >= -230.881425454383)
    m.Equation(x[2] - 195.858591670881*x[76] >= -195.858591670881)
    m.Equation(x[3] - 195.858591670881*x[77] >= -195.858591670881)
    m.Equation(x[4] - 87.2213765084548*x[78] >= -87.2213765084548)
    m.Equation(x[5] - 25.2192935471771*x[79] >= -25.2192935471771)
    m.Equation(x[6] - 28.4681669051455*x[80] >= -28.4681669051455)
    m.Equation(x[8] - 53.5309450076729*x[81] >= -53.5309450076729)
    m.Equation(x[11] - 88.7710296317997*x[82] >= -88.7710296317997)
    m.Equation(x[12] - 10.7961327691767*x[83] >= -10.7961327691767)
    m.Equation(x[13] - 70.7782927092091*x[84] >= -70.7782927092091)
    m.Equation(x[14] - 8.6078966125965*x[85] >= -8.6078966125965)
    m.Equation(x[15] - 61.2578302162646*x[86] >= -61.2578302162646)
    m.Equation(x[16] - 62.7705970255575*x[87] >= -62.7705970255575)
    m.Equation(x[17] - 177.542059263599*x[88] >= -177.542059263599)
    m.Equation(x[0] - 230.881425454383*x[74] <= 0)
    m.Equation(x[1] - 230.881425454383*x[75] <= 0)
    m.Equation(x[2] - 173.61748395652*x[76] <= 0)
    m.Equation(x[3] - 173.61748395652*x[77] <= 0)
    m.Equation(x[4] - 94.0874240733678*x[78] <= 0)
    m.Equation(x[5] - 22.3554670513479*x[79] <= 0)
    m.Equation(x[6] - 28.4681669051455*x[80] <= 0)
    m.Equation(x[8] - 64.6899637554959*x[81] <= 0)
    m.Equation(x[11] - 79.1325369145847*x[82] <= 0)
    m.Equation(x[12] - 9.62392098452798*x[83] <= 0)
    m.Equation(x[13] - 79.3992226757409*x[84] <= 0)
    m.Equation(x[14] - 9.65635470639685*x[85] <= 0)
    m.Equation(x[15] - 61.2578302162646*x[86] <= 0)
    m.Equation(x[16] - 62.7705970255575*x[87] <= 0)
    m.Equation(x[17] - 177.542059263599*x[88] <= 0)
    m.Minimize(2.28*x[44] + 2.28*x[47] + 1.68*x[51] + 1.68*x[52] + 2.28*x[53])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
