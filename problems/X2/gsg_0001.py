"""gsg_0001

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  144 variables (0 integer), 112 equations, 71 slacks
Model:        73 variables, 112 constraints (41 equalities), 326 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints; functions: powers; fixed variables
Reference:    2378.160513, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       gsg_0001.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=140) for _ in range(22)]
    x.append(m.Param(0.2))
    x += [m.Var(0.2, lb=0.2, ub=10000) for _ in range(10)]
    x.append(m.Param(0.01))
    x += [m.Var(0.01, lb=0.01, ub=10000) for _ in range(10)]
    x.append(m.Param(12.735))
    x += [m.Var(0, lb=0, ub=140) for _ in range(10)]
    x.append(m.Param(0.1))
    x += [m.Var(0.1, lb=0.1, ub=10000) for _ in range(10)]
    x.append(m.Param(0))
    x += [m.Var(0, lb=0, ub=400) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=30000))
    m.Equation(x[77] - 40*x[44] - 24.5565301416304*x[45] - 15.07557931492*x[46] - 9.25509794623431*x[47]
        - 5.6818272920111*x[48] - 3.48814907889522*x[49] - 2.14142094985976*x[50] - 1.31464670252875*x[51]
        - 0.807079034406055*x[52] - 0.495476515876756*x[53] - 0.304179599914939*x[54]
        - 15*((5*x[22])**(-0.1)*x[0]) - 130*((100*x[33])**(-0.3)*x[11]) - 30*x[0] - 30*x[11]
        - 0.613913253540759*(15*((5*x[23])**(-0.1)*x[1]) + 130*((100*x[34])**(-0.3)*x[12]) + 30*x[1] + 30*x[12])
        - 0.376889482873*(15*((5*x[24])**(-0.1)*x[2]) + 130*((100*x[35])**(-0.3)*x[13]) + 30*x[2] + 30*x[13])
        - 0.231377448655858*(15*((5*x[25])**(-0.1)*x[3]) + 130*((100*x[36])**(-0.3)*x[14]) + 30*x[3] + 30*x[14])
        - 0.142045682300278*(15*((5*x[26])**(-0.1)*x[4]) + 130*((100*x[37])**(-0.3)*x[15]) + 30*x[4] + 30*x[15])
        - 0.0872037269723804*(15*((5*x[27])**(-0.1)*x[5]) + 130*((100*x[38])**(-0.3)*x[16]) + 30*x[5] + 30*x[16])
        - 0.0535355237464941*(15*((5*x[28])**(-0.1)*x[6]) + 130*((100*x[39])**(-0.3)*x[17]) + 30*x[6] + 30*x[17])
        - 0.0328661675632188*(15*((5*x[29])**(-0.1)*x[7]) + 130*((100*x[40])**(-0.3)*x[18]) + 30*x[7] + 30*x[18])
        - 0.0201769758601514*(15*((5*x[30])**(-0.1)*x[8]) + 130*((100*x[41])**(-0.3)*x[19]) + 30*x[8] + 30*x[19])
        - 0.0123869128969189*(15*((5*x[31])**(-0.1)*x[9]) + 130*((100*x[42])**(-0.3)*x[20]) + 30*x[9] + 30*x[20])
        - 0.00760448999787347*(15*((5*x[32])**(-0.1)*x[10]) + 130*((100*x[43])**(-0.3)*x[21]) + 30*x[10] + 30*x[21]) == 0)
    m.Equation(x[0] + x[11] + x[44] >= 12.735)
    m.Equation(x[1] + x[12] + x[45] >= 18.523)
    m.Equation(x[2] + x[13] + x[46] >= 24.42)
    m.Equation(x[3] + x[14] + x[47] >= 30.729)
    m.Equation(x[4] + x[15] + x[48] >= 41.698)
    m.Equation(x[5] + x[16] + x[49] >= 52.802)
    m.Equation(x[6] + x[17] + x[50] >= 65.155)
    m.Equation(x[7] + x[18] + x[51] >= 81.675)
    m.Equation(x[8] + x[19] + x[52] >= 98.667)
    m.Equation(x[9] + x[20] + x[53] >= 115.501)
    m.Equation(x[10] + x[21] + x[54] >= 133.561)
    m.Equation(x[45] - 0.744093914896725*x[44] >= 0)
    m.Equation(x[46] - 0.744093914896725*x[45] >= 0)
    m.Equation(x[47] - 0.744093914896725*x[46] >= 0)
    m.Equation(x[48] - 0.744093914896725*x[47] >= 0)
    m.Equation(x[49] - 0.744093914896725*x[48] >= 0)
    m.Equation(x[50] - 0.744093914896725*x[49] >= 0)
    m.Equation(x[51] - 0.744093914896725*x[50] >= 0)
    m.Equation(x[52] - 0.744093914896725*x[51] >= 0)
    m.Equation(x[53] - 0.744093914896725*x[52] >= 0)
    m.Equation(x[54] - 0.744093914896725*x[53] >= 0)
    m.Equation(x[1] - 0.744093914896725*x[0] >= 0)
    m.Equation(x[2] - 0.744093914896725*x[1] >= 0)
    m.Equation(x[3] - 0.744093914896725*x[2] >= 0)
    m.Equation(x[4] - 0.744093914896725*x[3] >= 0)
    m.Equation(x[5] - 0.744093914896725*x[4] >= 0)
    m.Equation(x[6] - 0.744093914896725*x[5] >= 0)
    m.Equation(x[7] - 0.744093914896725*x[6] >= 0)
    m.Equation(x[8] - 0.744093914896725*x[7] >= 0)
    m.Equation(x[9] - 0.744093914896725*x[8] >= 0)
    m.Equation(x[10] - 0.744093914896725*x[9] >= 0)
    m.Equation(x[12] - 0.744093914896725*x[11] >= 0)
    m.Equation(x[13] - 0.744093914896725*x[12] >= 0)
    m.Equation(x[14] - 0.744093914896725*x[13] >= 0)
    m.Equation(x[15] - 0.744093914896725*x[14] >= 0)
    m.Equation(x[16] - 0.744093914896725*x[15] >= 0)
    m.Equation(x[17] - 0.744093914896725*x[16] >= 0)
    m.Equation(x[18] - 0.744093914896725*x[17] >= 0)
    m.Equation(x[19] - 0.744093914896725*x[18] >= 0)
    m.Equation(x[20] - 0.744093914896725*x[19] >= 0)
    m.Equation(x[21] - 0.744093914896725*x[20] >= 0)
    m.Equation(x[45] - 4*x[44] <= 0.18523)
    m.Equation(x[46] - 4*x[45] <= 0.2442)
    m.Equation(x[47] - 4*x[46] <= 0.30729)
    m.Equation(x[48] - 4*x[47] <= 0.41698)
    m.Equation(x[49] - 4*x[48] <= 0.52802)
    m.Equation(x[50] - 4*x[49] <= 0.65155)
    m.Equation(x[51] - 4*x[50] <= 0.81675)
    m.Equation(x[52] - 4*x[51] <= 0.98667)
    m.Equation(x[53] - 4*x[52] <= 1.15501)
    m.Equation(x[54] - 4*x[53] <= 1.33561)
    m.Equation(x[1] - 4*x[0] <= 0.18523)
    m.Equation(x[2] - 4*x[1] <= 0.2442)
    m.Equation(x[3] - 4*x[2] <= 0.30729)
    m.Equation(x[4] - 4*x[3] <= 0.41698)
    m.Equation(x[5] - 4*x[4] <= 0.52802)
    m.Equation(x[6] - 4*x[5] <= 0.65155)
    m.Equation(x[7] - 4*x[6] <= 0.81675)
    m.Equation(x[8] - 4*x[7] <= 0.98667)
    m.Equation(x[9] - 4*x[8] <= 1.15501)
    m.Equation(x[10] - 4*x[9] <= 1.33561)
    m.Equation(x[12] - 4*x[11] <= 0.18523)
    m.Equation(x[13] - 4*x[12] <= 0.2442)
    m.Equation(x[14] - 4*x[13] <= 0.30729)
    m.Equation(x[15] - 4*x[14] <= 0.41698)
    m.Equation(x[16] - 4*x[15] <= 0.52802)
    m.Equation(x[17] - 4*x[16] <= 0.65155)
    m.Equation(x[18] - 4*x[17] <= 0.81675)
    m.Equation(x[19] - 4*x[18] <= 0.98667)
    m.Equation(x[20] - 4*x[19] <= 1.15501)
    m.Equation(x[21] - 4*x[20] <= 1.33561)
    m.Equation(x[56] - 5*x[44] - 5*x[45] - x[55] == 0)
    m.Equation(x[57] - 5*x[45] - 5*x[46] - x[56] == 0)
    m.Equation(x[58] - 5*x[46] - 5*x[47] - x[57] == 0)
    m.Equation(x[59] - 5*x[47] - 5*x[48] - x[58] == 0)
    m.Equation(x[60] - 5*x[48] - 5*x[49] - x[59] == 0)
    m.Equation(x[61] - 5*x[49] - 5*x[50] - x[60] == 0)
    m.Equation(x[62] - 5*x[50] - 5*x[51] - x[61] == 0)
    m.Equation(x[63] - 5*x[51] - 5*x[52] - x[62] == 0)
    m.Equation(x[64] - 5*x[52] - 5*x[53] - x[63] == 0)
    m.Equation(x[65] - 5*x[53] - 5*x[54] - x[64] == 0)
    m.Equation(x[23] - 5*x[0] - 5*x[1] - x[22] == 0)
    m.Equation(x[24] - 5*x[1] - 5*x[2] - x[23] == 0)
    m.Equation(x[25] - 5*x[2] - 5*x[3] - x[24] == 0)
    m.Equation(x[26] - 5*x[3] - 5*x[4] - x[25] == 0)
    m.Equation(x[27] - 5*x[4] - 5*x[5] - x[26] == 0)
    m.Equation(x[28] - 5*x[5] - 5*x[6] - x[27] == 0)
    m.Equation(x[29] - 5*x[6] - 5*x[7] - x[28] == 0)
    m.Equation(x[30] - 5*x[7] - 5*x[8] - x[29] == 0)
    m.Equation(x[31] - 5*x[8] - 5*x[9] - x[30] == 0)
    m.Equation(x[32] - 5*x[9] - 5*x[10] - x[31] == 0)
    m.Equation(x[34] - 5*x[11] - 5*x[12] - x[33] == 0)
    m.Equation(x[35] - 5*x[12] - 5*x[13] - x[34] == 0)
    m.Equation(x[36] - 5*x[13] - 5*x[14] - x[35] == 0)
    m.Equation(x[37] - 5*x[14] - 5*x[15] - x[36] == 0)
    m.Equation(x[38] - 5*x[15] - 5*x[16] - x[37] == 0)
    m.Equation(x[39] - 5*x[16] - 5*x[17] - x[38] == 0)
    m.Equation(x[40] - 5*x[17] - 5*x[18] - x[39] == 0)
    m.Equation(x[41] - 5*x[18] - 5*x[19] - x[40] == 0)
    m.Equation(x[42] - 5*x[19] - 5*x[20] - x[41] == 0)
    m.Equation(x[43] - 5*x[20] - 5*x[21] - x[42] == 0)
    m.Equation(x[67] - 0.850412249705536*x[44] - 0.850412249705536*x[45] - x[66] == 0)
    m.Equation(x[68] - 0.850412249705536*x[45] - 0.850412249705536*x[46] - x[67] == 0)
    m.Equation(x[69] - 0.850412249705536*x[46] - 0.850412249705536*x[47] - x[68] == 0)
    m.Equation(x[70] - 0.850412249705536*x[47] - 0.850412249705536*x[48] - x[69] == 0)
    m.Equation(x[71] - 0.850412249705536*x[48] - 0.850412249705536*x[49] - x[70] == 0)
    m.Equation(x[72] - 0.850412249705536*x[49] - 0.850412249705536*x[50] - x[71] == 0)
    m.Equation(x[73] - 0.850412249705536*x[50] - 0.850412249705536*x[51] - x[72] == 0)
    m.Equation(x[74] - 0.850412249705536*x[51] - 0.850412249705536*x[52] - x[73] == 0)
    m.Equation(x[75] - 0.850412249705536*x[52] - 0.850412249705536*x[53] - x[74] == 0)
    m.Equation(x[76] - 0.850412249705536*x[53] - 0.850412249705536*x[54] - x[75] == 0)
    m.Minimize(x[77])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
