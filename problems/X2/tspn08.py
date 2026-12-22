"""tspn08

Set:          X2, MINLPLib
Application:  Traveling Salesman Problem with Neighborhoods
Type:         MINLP, minimize
Solver size:  54 variables (28 integer), 18 equations, 10 slacks
Model:        44 variables, 18 constraints (8 equalities), 76 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; functions: sqrt
Reference:    290.5668539, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       tspn08.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(3, lb=3, ub=20))
    x.append(m.Var(55, lb=55, ub=68))
    x.append(m.Var(29, lb=29, ub=38))
    x.append(m.Var(12, lb=12, ub=22))
    x.append(m.Var(5, lb=5, ub=16))
    x.append(m.Var(82, lb=82, ub=91))
    x.append(m.Var(94, lb=94, ub=105))
    x.append(m.Var(0, lb=0, ub=17))
    x.append(m.Var(16, lb=16, ub=38))
    x.append(m.Var(97, lb=97, ub=114))
    x.append(m.Var(57, lb=57, ub=68))
    x.append(m.Var(108, lb=108, ub=125))
    x.append(m.Var(0, lb=0, ub=23))
    x.append(m.Var(7, lb=7, ub=25))
    x.append(m.Var(48, lb=48, ub=74))
    x.append(m.Var(88, lb=88, ub=112))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(28)]
    m.Equation(0.013840830449827*x[0]**2 - 0.318339100346021*x[0] + 0.0236686390532544*x[1]**2 - 2.9112426035503*x[1] <= -90.3511598861612)
    m.Equation(0.0493827160493827*x[2]**2 - 3.30864197530864*x[2] + 0.04*x[3]**2 - 1.36*x[3] <= -65.9797530864197)
    m.Equation(0.0330578512396694*x[4]**2 - 0.694214876033058*x[4] + 0.0493827160493827*x[5]**2
        - 8.54320987654321*x[5] <= -372.138455259667)
    m.Equation(0.0330578512396694*x[6]**2 - 6.57851239669422*x[6] + 0.013840830449827*x[7]**2 - 0.235294117647059*x[7] <= -327.280991735537)
    m.Equation(0.00826446280991736*x[8]**2 - 0.446280991735537*x[8] + 0.013840830449827*x[9]**2
        - 2.92041522491349*x[9] <= -159.076696502617)
    m.Equation(0.0330578512396694*x[10]**2 - 4.13223140495868*x[10] + 0.013840830449827*x[11]**2
        - 3.22491349480969*x[11] <= -315.983442477623)
    m.Equation(0.00756143667296786*x[12]**2 - 0.173913043478261*x[12] + 0.0123456790123457*x[13]**2
        - 0.395061728395062*x[13] <= -3.16049382716049)
    m.Equation(0.00591715976331361*x[14]**2 - 0.72189349112426*x[14] + 0.00694444444444444*x[15]**2
        - 1.38888888888889*x[15] <= -90.4621959237344)
    m.Equation(x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] == 2)
    m.Equation(x[16] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] == 2)
    m.Equation(x[17] + x[23] + x[29] + x[30] + x[31] + x[32] + x[33] == 2)
    m.Equation(x[18] + x[24] + x[29] + x[34] + x[35] + x[36] + x[37] == 2)
    m.Equation(x[19] + x[25] + x[30] + x[34] + x[38] + x[39] + x[40] == 2)
    m.Equation(x[20] + x[26] + x[31] + x[35] + x[38] + x[41] + x[42] == 2)
    m.Equation(x[21] + x[27] + x[32] + x[36] + x[39] + x[41] + x[43] == 2)
    m.Equation(x[22] + x[28] + x[33] + x[37] + x[40] + x[42] + x[43] == 2)
    m.Equation(x[17] + x[19] + x[20] + x[22] + x[30] + x[31] + x[33] + x[38] + x[40] + x[42] <= 4)
    m.Equation(x[16] + x[17] + x[18] + x[21] + x[23] + x[24] + x[27] + x[29] + x[32] + x[36] <= 4)
    m.Minimize(m.sqrt((x[0] - x[2])**2 + (x[1] - x[3])**2)*x[16] + m.sqrt((x[0] - x[4])**2 + (x[1] - x[5])**2)*x[17]
        + m.sqrt((x[0] - x[6])**2 + (x[1] - x[7])**2)*x[18]
        + m.sqrt((x[0] - x[8])**2 + (x[1] - x[9])**2)*x[19]
        + m.sqrt((x[0] - x[10])**2 + (x[1] - x[11])**2)*x[20]
        + m.sqrt((x[0] - x[12])**2 + (x[1] - x[13])**2)*x[21]
        + m.sqrt((x[0] - x[14])**2 + (x[1] - x[15])**2)*x[22]
        + m.sqrt((x[2] - x[4])**2 + (x[3] - x[5])**2)*x[23]
        + m.sqrt((x[2] - x[6])**2 + (x[3] - x[7])**2)*x[24]
        + m.sqrt((x[2] - x[8])**2 + (x[3] - x[9])**2)*x[25]
        + m.sqrt((x[2] - x[10])**2 + (x[3] - x[11])**2)*x[26]
        + m.sqrt((x[2] - x[12])**2 + (x[3] - x[13])**2)*x[27]
        + m.sqrt((x[2] - x[14])**2 + (x[3] - x[15])**2)*x[28]
        + m.sqrt((x[4] - x[6])**2 + (x[5] - x[7])**2)*x[29]
        + m.sqrt((x[4] - x[8])**2 + (x[5] - x[9])**2)*x[30]
        + m.sqrt((x[4] - x[10])**2 + (x[5] - x[11])**2)*x[31]
        + m.sqrt((x[4] - x[12])**2 + (x[5] - x[13])**2)*x[32]
        + m.sqrt((x[4] - x[14])**2 + (x[5] - x[15])**2)*x[33]
        + m.sqrt((x[6] - x[8])**2 + (x[7] - x[9])**2)*x[34]
        + m.sqrt((x[6] - x[10])**2 + (x[7] - x[11])**2)*x[35]
        + m.sqrt((x[6] - x[12])**2 + (x[7] - x[13])**2)*x[36]
        + m.sqrt((x[6] - x[14])**2 + (x[7] - x[15])**2)*x[37]
        + m.sqrt((x[8] - x[10])**2 + (x[9] - x[11])**2)*x[38]
        + m.sqrt((x[8] - x[12])**2 + (x[9] - x[13])**2)*x[39]
        + m.sqrt((x[8] - x[14])**2 + (x[9] - x[15])**2)*x[40]
        + m.sqrt((x[10] - x[12])**2 + (x[11] - x[13])**2)*x[41]
        + m.sqrt((x[10] - x[14])**2 + (x[11] - x[15])**2)*x[42]
        + m.sqrt((x[12] - x[14])**2 + (x[13] - x[15])**2)*x[43])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
