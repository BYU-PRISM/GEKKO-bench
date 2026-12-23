"""linspanh

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  linear network problem based on the spanish hydro-electric reservoir management problem SPANHYD
Type:         LP, minimize
Solver size:  81 variables (0 integer), 33 equations, 0 slacks
Model:        81 variables, 33 constraints (33 equalities), 195 linear or quadratic nonzeros
Features:     equality constraints only; fixed variables
Reference:    -77.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       linspanh.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x0 = [77, 1124.52, 158, 16, 0, 783.65, 11, 49, 2155.17, 252, 51.38, 140.21, 142.79, 21.91, 164.7, 58.19, 58.19, 
        61.08, 566.43, 583.57, 0, 0, 0, 0, 0, 0, 0, 0, 0, 77, 1049.53, 158, 16, 0, 738.43, 11, 49, 1835.36, 252, 
        32.06, 0, 4.2, 48.37, 52.57, 59.85, 59.85, 58.24, 0, 18.76, 0, 0, 0, 0, 0, 0, 0, 0, 0, 77, 1081.87, 158, 
        16, 0, 696.71, 11, 49, 1972.77, 252, 18.13, 0, 0, 18.13, 18.13, 5.81, 5.81, 0, 0, 6.02, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 77, 1100, 158, 16, 0, 700, 11, 49, 2000, 252]
    lb = [77, 1124.52, 158, 16, 0, 783.65, 11, 49, 2155.17, 252, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 77, 403.4, 158, 16, 0, 502, 11, 49, 915.3, 252, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 77, 403.4, 158, 16, 0, 505.64, 11, 49, 915.3, 252, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 
        0, 0, 0, 0, 0, 0, 77, 1100, 158, 16, 0, 700, 11, 49, 2000, 252]
    ub = [77.01, 1124.53, 158.01, 16.01, 0, 783.66, 11.01, 49.01, 2155.18, 252.01, 397.84, 222.32, 205.63, 205.63, 
        205.63, 124.83, 127.01, 61.08, 614.84, 778.08, 3024, 3024, 3024, 3024, 7257.6, 1209.6, 907.2, 7257.6, 
        7257.6, 77, 1312, 158, 16, 0, 928.46, 11, 49, 2611.6, 252, 397.84, 222.32, 205.63, 205.63, 205.63, 124.83, 
        127.01, 61.08, 614.84, 778.08, 3024, 3024, 3024, 3024, 7257.6, 1209.6, 907.2, 7257.6, 7257.6, 77, 1312, 
        158, 16, 0, 928.46, 11, 49, 2611.6, 252, 397.84, 222.32, 205.63, 205.63, 205.63, 124.83, 127.01, 61.08, 
        614.84, 778.08, 3024, 3024, 3024, 3024, 7257.6, 1209.6, 907.2, 7257.6, 7257.6, 77.01, 1100.01, 158.01, 
        16.01, 0, 700.01, 11.01, 49.01, 2000.01, 252.01]
    x = [m.Param(lb[i]) if lb[i] is not None and lb[i] == ub[i]
         else m.Var(x0[i], lb=lb[i], ub=ub[i]) for i in range(97)]
    m.Equation(x[0] - x[10] - x[20] - x[29] == -51.38)
    m.Equation(x[1] + x[10] - x[11] + x[20] - x[21] - x[30] == -13.84)
    m.Equation(x[2] + x[11] - x[12] + x[21] - x[22] - x[31] == -2.58)
    m.Equation(x[3] - x[13] - x[23] - x[32] == -21.91)
    m.Equation(x[4] + x[12] + x[13] - x[14] - x[33] == 0)
    m.Equation(x[5] - x[15] - x[24] - x[34] == -12.97)
    m.Equation(x[6] + x[15] - x[16] + x[24] - x[25] - x[35] == 0)
    m.Equation(x[7] + x[16] - x[17] + x[25] - x[26] - x[36] == -2.89)
    m.Equation(x[8] + x[14] + x[17] - x[18] + x[22] + x[23] + x[26] - x[27] - x[37] == -20.84)
    m.Equation(x[9] + x[18] - x[19] + x[27] - x[28] - x[38] == -17.14)
    m.Equation(x[29] - x[39] - x[49] - x[58] == -32.06)
    m.Equation(x[30] + x[39] - x[40] + x[49] - x[50] - x[59] == -0.28)
    m.Equation(x[31] + x[40] - x[41] + x[50] - x[51] - x[60] == -4.2)
    m.Equation(x[32] - x[42] - x[52] - x[61] == -48.37)
    m.Equation(x[33] + x[41] + x[42] - x[43] - x[62] == 0)
    m.Equation(x[34] - x[44] - x[53] - x[63] == -18.13)
    m.Equation(x[35] + x[44] - x[45] + x[53] - x[54] - x[64] == 0)
    m.Equation(x[36] + x[45] - x[46] + x[54] - x[55] - x[65] == 1.61)
    m.Equation(x[37] + x[43] + x[46] - x[47] + x[51] + x[52] + x[55] - x[56] - x[66] == -26.6)
    m.Equation(x[38] + x[47] - x[48] + x[56] - x[57] - x[67] == -18.76)
    m.Equation(x[58] - x[68] - x[78] - x[87] == -18.13)
    m.Equation(x[59] + x[68] - x[69] + x[78] - x[79] - x[88] == 0)
    m.Equation(x[60] + x[69] - x[70] + x[79] - x[80] - x[89] == 0)
    m.Equation(x[61] - x[71] - x[81] - x[90] == -18.13)
    m.Equation(x[62] + x[70] + x[71] - x[72] - x[91] == 0)
    m.Equation(x[63] - x[73] - x[82] - x[92] == -9.1)
    m.Equation(x[64] + x[73] - x[74] + x[82] - x[83] - x[93] == 0)
    m.Equation(x[65] + x[74] - x[75] + x[83] - x[84] - x[94] == 5.81)
    m.Equation(x[66] + x[72] + x[75] - x[76] + x[80] + x[81] + x[84] - x[85] - x[95] == -9.1)
    m.Equation(x[67] + x[76] - x[77] + x[85] - x[86] - x[96] == -6.02)
    m.Equation(x[19] + x[28] + x[48] + x[57] + x[77] + x[86] == 608.35)
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] == -4626.34)
    m.Equation(x[87] + x[88] + x[89] + x[90] + x[91] + x[92] + x[93] + x[94] + x[95] + x[96] == 4363)
    m.Minimize(-x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
