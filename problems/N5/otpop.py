"""otpop

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  oil pricing and extraction
Type:         NLP, minimize
Solver size:  92 variables (0 integer), 76 equations, 0 slacks
Model:        92 variables, 76 constraints (76 equalities), 184 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints; functions: powers; fixed variables
Reference:    -1.09918083581e-08, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       otpop.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Param(10))
    x += [m.Var(1, lb=1) for _ in range(16)]
    x += [m.Var(0) for _ in range(49)]
    x.append(m.Param(29.4))
    x.append(m.Var(0, lb=0, ub=35.25))
    x.append(m.Var(0, lb=0, ub=38.25))
    x.append(m.Var(0, lb=0, ub=41.25))
    x.append(m.Var(0, lb=0, ub=44.25))
    x.append(m.Var(0, lb=0, ub=47.25))
    x.append(m.Var(0, lb=0, ub=50.25))
    x.append(m.Var(0, lb=0, ub=51.15))
    x.append(m.Var(0, lb=0, ub=52.05))
    x.append(m.Var(0, lb=0, ub=52.95))
    x.append(m.Var(0, lb=0, ub=53.85))
    x.append(m.Var(0, lb=0, ub=54.75))
    x.append(m.Var(0, lb=0, ub=55.65))
    x.append(m.Var(0, lb=0, ub=56.55))
    x.append(m.Var(0, lb=0, ub=57.45))
    x.append(m.Var(0, lb=0, ub=58.35))
    x.append(m.Var(0, lb=0, ub=59.25))
    x.append(m.Var(0))
    x += [m.Param(3.5) for _ in range(7)]
    x.append(m.Param(4))
    x.append(m.Param(7))
    x += [m.Var(0) for _ in range(10)]
    m.Equation(x[66] - x[17] + x[33]*x[0]**0.2 == 0)
    m.Equation(x[67] - x[18] + x[34]*x[1]**0.2 == 0)
    m.Equation(x[68] - x[19] + x[35]*x[2]**0.2 == 0)
    m.Equation(x[69] - x[20] + x[36]*x[3]**0.2 == 0)
    m.Equation(x[70] - x[21] + x[37]*x[4]**0.2 == 0)
    m.Equation(x[71] - x[22] + x[38]*x[5]**0.2 == 0)
    m.Equation(x[72] - x[23] + x[39]*x[6]**0.2 == 0)
    m.Equation(x[73] - x[24] + x[40]*x[7]**0.2 == 0)
    m.Equation(x[74] - x[25] + x[41]*x[8]**0.2 == 0)
    m.Equation(x[75] - x[26] + x[42]*x[9]**0.2 == 0)
    m.Equation(x[76] - x[27] + x[43]*x[10]**0.2 == 0)
    m.Equation(x[77] - x[28] + x[44]*x[11]**0.2 == 0)
    m.Equation(x[78] - x[29] + x[45]*x[12]**0.2 == 0)
    m.Equation(x[79] - x[30] + x[46]*x[13]**0.2 == 0)
    m.Equation(x[80] - x[31] + x[47]*x[14]**0.2 == 0)
    m.Equation(x[81] - x[32] + x[48]*x[15]**0.2 == 0)
    m.Equation(x[82] - x[83] + x[49]*x[16]**0.2 == 0)
    m.Equation(x[34] - x[33] - 0.00429596009984836*(x[17]*(x[50] - 3)) == 0)
    m.Equation(x[35] - x[34] - 0.00429596009984836*(x[18]*(x[51] - 3)) == 0)
    m.Equation(x[36] - x[35] - 0.00429596009984836*(x[19]*(x[52] - 3)) == 0)
    m.Equation(x[37] - x[36] - 0.00429596009984836*(x[20]*(x[53] - 3)) == 0)
    m.Equation(x[38] - x[37] - 0.00429596009984836*(x[21]*(x[54] - 3)) == 0)
    m.Equation(x[39] - x[38] - 0.00429596009984836*(x[22]*(x[55] - 3)) == 0)
    m.Equation(x[40] - x[39] - 0.00429596009984836*(x[23]*(x[56] - 3)) == 0)
    m.Equation(x[41] - x[40] - 0.00429596009984836*(x[24]*(x[57] - 3)) == 0)
    m.Equation(x[42] - x[41] - 0.00429596009984836*(x[25]*(x[58] - 3)) == 0)
    m.Equation(x[43] - x[42] - 0.00429596009984836*(x[26]*(x[59] - 3)) == 0)
    m.Equation(x[44] - x[43] - 0.00429596009984836*(x[27]*(x[60] - 3)) == 0)
    m.Equation(x[45] - x[44] - 0.00429596009984836*(x[28]*(x[61] - 3)) == 0)
    m.Equation(x[46] - x[45] - 0.00429596009984836*(x[29]*(x[62] - 3)) == 0)
    m.Equation(x[47] - x[46] - 0.00429596009984836*(x[30]*(x[63] - 3)) == 0)
    m.Equation(x[48] - x[47] - 0.00429596009984836*(x[31]*(x[64] - 3)) == 0)
    m.Equation(x[49] - x[48] - 0.00429596009984836*(x[32]*(x[65] - 3)) == 0)
    m.Equation(x[17] == 88.2)
    m.Equation(x[18] == 91.728)
    m.Equation(x[19] == 95.39712)
    m.Equation(x[20] == 99.2130048)
    m.Equation(x[21] == 103.181524992)
    m.Equation(x[22] == 107.30878599168)
    m.Equation(x[23] == 111.601137431347)
    m.Equation(x[24] == 116.065182928601)
    m.Equation(x[25] == 120.707790245745)
    m.Equation(x[26] == 125.536101855575)
    m.Equation(x[27] == 130.557545929798)
    m.Equation(x[28] == 135.77984776699)
    m.Equation(x[29] == 141.21104167767)
    m.Equation(x[30] == 146.859483344776)
    m.Equation(x[31] == 152.733862678567)
    m.Equation(x[32] == 158.84321718571)
    m.Equation(x[83] == 165.196945873138)
    m.Equation(x[93] - 0.5*x[84] == 0)
    m.Equation(x[94] - 0.3*x[84] - 0.5*x[85] == 0)
    m.Equation(x[95] - 0.2*x[84] - 0.3*x[85] - 0.5*x[86] == 0)
    m.Equation(x[96] - 0.2*x[85] - 0.3*x[86] - 0.5*x[87] == 0)
    m.Equation(x[97] - 0.2*x[86] - 0.3*x[87] - 0.5*x[88] == 0)
    m.Equation(x[98] - 0.2*x[87] - 0.3*x[88] - 0.5*x[89] == 0)
    m.Equation(x[50] - 0.2*x[88] - 0.3*x[89] - 0.5*x[90] == 0)
    m.Equation(x[51] - 0.2*x[89] - 0.3*x[90] - 0.5*x[91] == 0)
    m.Equation(x[52] - 0.2*x[90] - 0.3*x[91] - 0.5*x[92] == 0)
    m.Equation(x[53] - 0.5*x[0] - 0.2*x[91] - 0.3*x[92] == 0)
    m.Equation(x[54] - 0.3*x[0] - 0.5*x[1] - 0.2*x[92] == 0)
    m.Equation(x[55] - 0.2*x[0] - 0.3*x[1] - 0.5*x[2] == 0)
    m.Equation(x[56] - 0.2*x[1] - 0.3*x[2] - 0.5*x[3] == 0)
    m.Equation(x[57] - 0.2*x[2] - 0.3*x[3] - 0.5*x[4] == 0)
    m.Equation(x[58] - 0.2*x[3] - 0.3*x[4] - 0.5*x[5] == 0)
    m.Equation(x[59] - 0.2*x[4] - 0.3*x[5] - 0.5*x[6] == 0)
    m.Equation(x[60] - 0.2*x[5] - 0.3*x[6] - 0.5*x[7] == 0)
    m.Equation(x[61] - 0.2*x[6] - 0.3*x[7] - 0.5*x[8] == 0)
    m.Equation(x[62] - 0.2*x[7] - 0.3*x[8] - 0.5*x[9] == 0)
    m.Equation(x[63] - 0.2*x[8] - 0.3*x[9] - 0.5*x[10] == 0)
    m.Equation(x[64] - 0.2*x[9] - 0.3*x[10] - 0.5*x[11] == 0)
    m.Equation(x[65] - 0.2*x[10] - 0.3*x[11] - 0.5*x[12] == 0)
    m.Equation(x[99] - 0.2*x[11] - 0.3*x[12] - 0.5*x[13] == 0)
    m.Equation(x[100] - 0.2*x[12] - 0.3*x[13] - 0.5*x[14] == 0)
    m.Equation(x[101] - 0.2*x[13] - 0.3*x[14] - 0.5*x[15] == 0)
    m.Equation(x[102] - 0.2*x[14] - 0.3*x[15] - 0.5*x[16] == 0)
    m.Minimize((10 - x[0])**2 + (10.2 - x[1])**2 + (10.404 - x[2])**2 + (10.61208 - x[3])**2 + (10.8243216 - x[4])**2
        + (11.040808032 - x[5])**2 + (11.26162419264 - x[6])**2 + (11.4868566764928 - x[7])**2
        + (11.7165938100227 - x[8])**2 + (11.9509256862231 - x[9])**2 + (12.1899441999476 - x[10])**2
        + (12.4337430839465 - x[11])**2 + (12.6824179456255 - x[12])**2 + (12.936066304538 - x[13])**2
        + (13.1947876306287 - x[14])**2 + (13.4586833832413 - x[15])**2 + (13.7278570509061 - x[16])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
