"""gasnet

Set:          X2, MINLPLib
Application:  Gas Transmission Network Design
Type:         MINLP, minimize
Solver size:  107 variables (10 integer), 69 equations, 21 slacks
Model:        86 variables, 69 constraints (48 equalities), 136 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: division
              powers; fixed variables
Reference:    6999381.562, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       gasnet.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(20, lb=2, ub=200) for _ in range(11)]
    x += [m.Var(200, lb=200, ub=1000) for _ in range(11)]
    x.append(m.Param(500))
    x += [m.Var(200, lb=200, ub=1000) for _ in range(6)]
    x.append(m.Param(600))
    x += [m.Var(200, lb=200, ub=1000) for _ in range(3)]
    x.append(m.Param(300))
    x += [m.Var(18, lb=4, ub=36) for _ in range(3)]
    x += [m.Var(4, lb=4, ub=18) for _ in range(8)]
    x.append(m.Param(600))
    x += [m.Var(200, lb=200, ub=600) for _ in range(11)]
    x += [m.Var(1, lb=1, ub=2) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x += [m.Var(0, lb=0) for _ in range(10)]
    x += [m.Var(0) for _ in range(3)]
    m.Equation(x[0] - 7.58641e-07*(x[34]**5.33333333333333*(x[11]**2 - x[23]**2))/x[46]**2 == 0)
    m.Equation(x[1] - 7.58641e-07*(x[35]**5.33333333333333*(x[12]**2 - x[24]**2))/x[47]**2 == 0)
    m.Equation(x[2] - 7.58641e-07*(x[36]**5.33333333333333*(x[13]**2 - x[25]**2))/x[48]**2 == 0)
    m.Equation(x[3] - 7.58641e-07*(x[37]**5.33333333333333*(x[14]**2 - x[26]**2))/x[49]**2 == 0)
    m.Equation(x[4] - 7.58641e-07*(x[38]**5.33333333333333*(x[15]**2 - x[27]**2))/x[50]**2 == 0)
    m.Equation(x[5] - 7.58641e-07*(x[39]**5.33333333333333*(x[16]**2 - x[28]**2))/x[51]**2 == 0)
    m.Equation(x[6] - 7.58641e-07*(x[40]**5.33333333333333*(x[17]**2 - x[29]**2))/x[52]**2 == 0)
    m.Equation(x[7] - 7.58641e-07*(x[41]**5.33333333333333*(x[18]**2 - x[30]**2))/x[53]**2 == 0)
    m.Equation(x[8] - 7.58641e-07*(x[42]**5.33333333333333*(x[19]**2 - x[31]**2))/x[54]**2 == 0)
    m.Equation(x[9] - 7.58641e-07*(x[43]**5.33333333333333*(x[20]**2 - x[32]**2))/x[55]**2 == 0)
    m.Equation(x[10] - 7.58641e-07*(x[44]**5.33333333333333*(x[21]**2 - x[33]**2))/x[56]**2 == 0)
    m.Equation(x[45] - x[46] - 0.005*(x[45]*x[67]) == 0)
    m.Equation(x[46] - x[47] - 0.005*(x[46]*x[68]) == 0)
    m.Equation(x[47] - x[48] - 0.005*(x[47]*x[69]) == 0)
    m.Equation(x[48] - x[49] - x[53] - 0.005*(x[48]*x[70]) == 0)
    m.Equation(x[49] - x[50] - 0.005*(x[49]*x[71]) == 0)
    m.Equation(x[50] - x[51] - 0.005*(x[50]*x[72]) == 0)
    m.Equation(x[51] - x[52] - 0.005*(x[51]*x[73]) == 0)
    m.Equation(x[53] - x[54] - 0.005*(x[53]*x[74]) == 0)
    m.Equation(x[54] - x[55] - 0.005*(x[54]*x[75]) == 0)
    m.Equation(x[55] - x[56] - 0.005*(x[55]*x[76]) == 0)
    m.Equation(x[77] - (214.9812*x[57]**0.181587301587302 - 214.9812)*x[46] == 0)
    m.Equation(x[78] - (214.9812*x[58]**0.181587301587302 - 214.9812)*x[47] == 0)
    m.Equation(x[79] - (214.9812*x[59]**0.181587301587302 - 214.9812)*x[48] == 0)
    m.Equation(x[80] - (214.9812*x[60]**0.181587301587302 - 214.9812)*x[49] == 0)
    m.Equation(x[80] - (214.9812*x[60]**0.181587301587302 - 214.9812)*x[53] == 0)
    m.Equation(x[81] - (214.9812*x[61]**0.181587301587302 - 214.9812)*x[50] == 0)
    m.Equation(x[82] - (214.9812*x[62]**0.181587301587302 - 214.9812)*x[51] == 0)
    m.Equation(x[83] - (214.9812*x[63]**0.181587301587302 - 214.9812)*x[52] == 0)
    m.Equation(x[84] - (214.9812*x[64]**0.181587301587302 - 214.9812)*x[54] == 0)
    m.Equation(x[85] - (214.9812*x[65]**0.181587301587302 - 214.9812)*x[55] == 0)
    m.Equation(x[86] - (214.9812*x[66]**0.181587301587302 - 214.9812)*x[56] == 0)
    m.Equation(x[57]*x[22] - x[11] == 0)
    m.Equation(x[58]*x[23] - x[12] == 0)
    m.Equation(x[59]*x[24] - x[13] == 0)
    m.Equation(x[60]*x[25] - x[14] == 0)
    m.Equation(x[60]*x[25] - x[18] == 0)
    m.Equation(x[61]*x[26] - x[15] == 0)
    m.Equation(x[62]*x[27] - x[16] == 0)
    m.Equation(x[63]*x[28] - x[17] == 0)
    m.Equation(x[64]*x[30] - x[19] == 0)
    m.Equation(x[65]*x[31] - x[20] == 0)
    m.Equation(x[66]*x[32] - x[21] == 0)
    m.Equation(x[87] - 870*(x[0]*x[34]) - 870*(x[1]*x[35]) - 870*(x[2]*x[36]) - 870*(x[3]*x[37]) - 870*(x[4]*x[38])
        - 870*(x[5]*x[39]) - 870*(x[6]*x[40]) - 870*(x[7]*x[41]) - 870*(x[8]*x[42]) - 870*(x[9]*x[43])
        - 870*(x[10]*x[44]) == 0)
    m.Equation(x[11] - x[23] >= 0)
    m.Equation(x[12] - x[24] >= 0)
    m.Equation(x[13] - x[25] >= 0)
    m.Equation(x[14] - x[26] >= 0)
    m.Equation(x[15] - x[27] >= 0)
    m.Equation(x[16] - x[28] >= 0)
    m.Equation(x[17] - x[29] >= 0)
    m.Equation(x[18] - x[30] >= 0)
    m.Equation(x[19] - x[31] >= 0)
    m.Equation(x[20] - x[32] >= 0)
    m.Equation(x[21] - x[33] >= 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] == 175)
    m.Equation(x[0] + x[1] + x[2] + x[7] + x[8] + x[9] + x[10] == 200)
    m.Equation(x[57] - x[67] <= 1)
    m.Equation(x[58] - x[68] <= 1)
    m.Equation(x[59] - x[69] <= 1)
    m.Equation(x[60] - x[70] <= 1)
    m.Equation(x[61] - x[71] <= 1)
    m.Equation(x[62] - x[72] <= 1)
    m.Equation(x[63] - x[73] <= 1)
    m.Equation(x[64] - x[74] <= 1)
    m.Equation(x[65] - x[75] <= 1)
    m.Equation(x[66] - x[76] <= 1)
    m.Equation(x[88] - 10000*x[67] - 10000*x[68] - 10000*x[69] - 10000*x[70] - 10000*x[71] - 10000*x[72] - 10000*x[73]
        - 10000*x[74] - 10000*x[75] - 10000*x[76] - 70*x[77] - 70*x[78] - 70*x[79] - 70*x[80] - 70*x[81]
        - 70*x[82] - 70*x[83] - 70*x[84] - 70*x[85] - 70*x[86] == 0)
    m.Equation(x[89] - 8*x[77] - 8*x[78] - 8*x[79] - 8*x[80] - 8*x[81] - 8*x[82] - 8*x[83] - 8*x[84] - 8*x[85]
        - 8*x[86] == 0)
    m.Minimize(x[87] + x[88] + x[89])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
