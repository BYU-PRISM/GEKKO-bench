"""tspn10

Set:          X2, MINLPLib
Application:  Traveling Salesman Problem with Neighborhoods
Type:         MINLP, minimize
Solver size:  76 variables (45 integer), 21 equations, 11 slacks
Model:        65 variables, 21 constraints (10 equalities), 93 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; functions: sqrt
Reference:    225.1260716, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tspn10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(69, lb=69, ub=72))
    x.append(m.Var(7, lb=7, ub=20))
    x.append(m.Var(109, lb=109, ub=123))
    x.append(m.Var(76, lb=76, ub=87))
    x.append(m.Var(42, lb=42, ub=61))
    x.append(m.Var(63, lb=63, ub=72))
    x.append(m.Var(93, lb=93, ub=103))
    x.append(m.Var(60, lb=60, ub=68))
    x.append(m.Var(80, lb=80, ub=95))
    x.append(m.Var(0, lb=0, ub=17))
    x.append(m.Var(69, lb=69, ub=90))
    x.append(m.Var(91, lb=91, ub=101))
    x.append(m.Var(44, lb=44, ub=55))
    x.append(m.Var(53, lb=53, ub=61))
    x.append(m.Var(65, lb=65, ub=80))
    x.append(m.Var(89, lb=89, ub=110))
    x.append(m.Var(118, lb=118, ub=123))
    x.append(m.Var(20, lb=20, ub=42))
    x.append(m.Var(78, lb=78, ub=89))
    x.append(m.Var(32, lb=32, ub=45))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(45)]
    m.Equation(0.444444444444444*x[0]**2 - 62.6666666666667*x[0] + 0.0236686390532544*x[1]**2 - 0.63905325443787*x[1] <= -2212.31360946746)
    m.Equation(0.0204081632653061*x[2]**2 - 4.73469387755102*x[2] + 0.0330578512396694*x[3]**2 - 5.38842975206612*x[3] <= -493.190757294653)
    m.Equation(0.0110803324099723*x[4]**2 - 1.14127423822715*x[4] + 0.0493827160493827*x[5]**2 - 6.66666666666667*x[5] <= -253.387811634349)
    m.Equation(0.04*x[6]**2 - 7.84*x[6] + 0.0625*x[7]**2 - 8*x[7] <= -639.16)
    m.Equation(0.0177777777777778*x[8]**2 - 3.11111111111111*x[8] + 0.013840830449827*x[9]**2 - 0.235294117647059*x[9] <= -136.111111111111)
    m.Equation(0.0090702947845805*x[10]**2 - 1.4421768707483*x[10] + 0.04*x[11]**2 - 7.68*x[11] <= -424.966530612245)
    m.Equation(0.0330578512396694*x[12]**2 - 3.27272727272727*x[12] + 0.0625*x[13]**2 - 7.125*x[13] <= -283.0625)
    m.Equation(0.0177777777777778*x[14]**2 - 2.57777777777778*x[14] + 0.0090702947845805*x[15]**2
        - 1.80498866213152*x[15] <= -182.242630385488)
    m.Equation(0.16*x[16]**2 - 38.56*x[16] + 0.00826446280991736*x[17]**2 - 0.512396694214876*x[17] <= -2330.18214876033)
    m.Equation(0.0330578512396694*x[18]**2 - 5.52066115702479*x[18] + 0.0236686390532544*x[19]**2
        - 1.82248520710059*x[19] <= -264.570443542472)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] == 2)
    m.Equation(x[20] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] == 2)
    m.Equation(x[21] + x[29] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42] + x[43] == 2)
    m.Equation(x[22] + x[30] + x[37] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] == 2)
    m.Equation(x[23] + x[31] + x[38] + x[44] + x[50] + x[51] + x[52] + x[53] + x[54] == 2)
    m.Equation(x[24] + x[32] + x[39] + x[45] + x[50] + x[55] + x[56] + x[57] + x[58] == 2)
    m.Equation(x[25] + x[33] + x[40] + x[46] + x[51] + x[55] + x[59] + x[60] + x[61] == 2)
    m.Equation(x[26] + x[34] + x[41] + x[47] + x[52] + x[56] + x[59] + x[62] + x[63] == 2)
    m.Equation(x[27] + x[35] + x[42] + x[48] + x[53] + x[57] + x[60] + x[62] + x[64] == 2)
    m.Equation(x[28] + x[36] + x[43] + x[49] + x[54] + x[58] + x[61] + x[63] + x[64] == 2)
    m.Equation(x[23] + x[28] + x[54] <= 2)
    m.Minimize(m.sqrt((x[0] - x[2])**2 + (x[1] - x[3])**2)*x[20] + m.sqrt((x[0] - x[4])**2 + (x[1] - x[5])**2)*x[21]
        + m.sqrt((x[0] - x[6])**2 + (x[1] - x[7])**2)*x[22]
        + m.sqrt((x[0] - x[8])**2 + (x[1] - x[9])**2)*x[23]
        + m.sqrt((x[0] - x[10])**2 + (x[1] - x[11])**2)*x[24]
        + m.sqrt((x[0] - x[12])**2 + (x[1] - x[13])**2)*x[25]
        + m.sqrt((x[0] - x[14])**2 + (x[1] - x[15])**2)*x[26]
        + m.sqrt((x[0] - x[16])**2 + (x[1] - x[17])**2)*x[27]
        + m.sqrt((x[0] - x[18])**2 + (x[1] - x[19])**2)*x[28]
        + m.sqrt((x[2] - x[4])**2 + (x[3] - x[5])**2)*x[29]
        + m.sqrt((x[2] - x[6])**2 + (x[3] - x[7])**2)*x[30]
        + m.sqrt((x[2] - x[8])**2 + (x[3] - x[9])**2)*x[31]
        + m.sqrt((x[2] - x[10])**2 + (x[3] - x[11])**2)*x[32]
        + m.sqrt((x[2] - x[12])**2 + (x[3] - x[13])**2)*x[33]
        + m.sqrt((x[2] - x[14])**2 + (x[3] - x[15])**2)*x[34]
        + m.sqrt((x[2] - x[16])**2 + (x[3] - x[17])**2)*x[35]
        + m.sqrt((x[2] - x[18])**2 + (x[3] - x[19])**2)*x[36]
        + m.sqrt((x[4] - x[6])**2 + (x[5] - x[7])**2)*x[37]
        + m.sqrt((x[4] - x[8])**2 + (x[5] - x[9])**2)*x[38]
        + m.sqrt((x[4] - x[10])**2 + (x[5] - x[11])**2)*x[39]
        + m.sqrt((x[4] - x[12])**2 + (x[5] - x[13])**2)*x[40]
        + m.sqrt((x[4] - x[14])**2 + (x[5] - x[15])**2)*x[41]
        + m.sqrt((x[4] - x[16])**2 + (x[5] - x[17])**2)*x[42]
        + m.sqrt((x[4] - x[18])**2 + (x[5] - x[19])**2)*x[43]
        + m.sqrt((x[6] - x[8])**2 + (x[7] - x[9])**2)*x[44]
        + m.sqrt((x[6] - x[10])**2 + (x[7] - x[11])**2)*x[45]
        + m.sqrt((x[6] - x[12])**2 + (x[7] - x[13])**2)*x[46]
        + m.sqrt((x[6] - x[14])**2 + (x[7] - x[15])**2)*x[47]
        + m.sqrt((x[6] - x[16])**2 + (x[7] - x[17])**2)*x[48]
        + m.sqrt((x[6] - x[18])**2 + (x[7] - x[19])**2)*x[49]
        + m.sqrt((x[8] - x[10])**2 + (x[9] - x[11])**2)*x[50]
        + m.sqrt((x[8] - x[12])**2 + (x[9] - x[13])**2)*x[51]
        + m.sqrt((x[8] - x[14])**2 + (x[9] - x[15])**2)*x[52]
        + m.sqrt((x[8] - x[16])**2 + (x[9] - x[17])**2)*x[53]
        + m.sqrt((x[8] - x[18])**2 + (x[9] - x[19])**2)*x[54]
        + m.sqrt((x[10] - x[12])**2 + (x[11] - x[13])**2)*x[55]
        + m.sqrt((x[10] - x[14])**2 + (x[11] - x[15])**2)*x[56]
        + m.sqrt((x[10] - x[16])**2 + (x[11] - x[17])**2)*x[57]
        + m.sqrt((x[10] - x[18])**2 + (x[11] - x[19])**2)*x[58]
        + m.sqrt((x[12] - x[14])**2 + (x[13] - x[15])**2)*x[59]
        + m.sqrt((x[12] - x[16])**2 + (x[13] - x[17])**2)*x[60]
        + m.sqrt((x[12] - x[18])**2 + (x[13] - x[19])**2)*x[61]
        + m.sqrt((x[14] - x[16])**2 + (x[15] - x[17])**2)*x[62]
        + m.sqrt((x[14] - x[18])**2 + (x[15] - x[19])**2)*x[63]
        + m.sqrt((x[16] - x[18])**2 + (x[17] - x[19])**2)*x[64])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
