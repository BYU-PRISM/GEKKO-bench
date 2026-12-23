"""transswitch0009p

Set:          X2, MINLPLib
Application:  Electricity Networks
Type:         MINLP, minimize
Solver size:  153 variables (9 integer), 139 equations, 84 slacks
Model:        69 variables, 139 constraints (55 equalities), 181 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: trigonometric
Reference:    5296.686204, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       transswitch0009p.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0) for _ in range(54)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    x += [m.Var(0) for _ in range(6)]
    m.Equation(x[9] - 17.0648464163823*(x[2]*x[5]*m.sin(x[47] - x[50])*x[54]) == 0)
    m.Equation(x[10] - 17.0648464163823*(x[5]*x[2]*m.sin(x[50] - x[47])*x[54]) == 0)
    m.Equation(x[11]
        - (1.61712247324614*x[6]**2 - 1.61712247324614*(x[6]*x[7]*m.cos(x[51] - x[52]))
        + 13.6979785969084*(x[6]*x[7]*m.sin(x[51] - x[52])))*x[55] == 0)
    m.Equation(x[12]
        - (1.61712247324614*x[7]**2 - 1.61712247324614*(x[7]*x[6]*m.cos(x[52] - x[51]))
        + 13.6979785969084*(x[7]*x[6]*m.sin(x[52] - x[51])))*x[55] == 0)
    m.Equation(x[13]
        - (1.28200913842411*x[4]**2 - 1.28200913842411*(x[4]*x[5]*m.cos(x[49] - x[50]))
        + 5.58824496236153*(x[4]*x[5]*m.sin(x[49] - x[50])))*x[56] == 0)
    m.Equation(x[14]
        - (1.28200913842411*x[5]**2 - 1.28200913842411*(x[5]*x[4]*m.cos(x[50] - x[49]))
        + 5.58824496236153*(x[5]*x[4]*m.sin(x[50] - x[49])))*x[56] == 0)
    m.Equation(x[15]
        - (1.1550874808901*x[5]**2 - 1.1550874808901*(x[5]*x[6]*m.cos(x[50] - x[51]))
        + 9.78427042636317*(x[5]*x[6]*m.sin(x[50] - x[51])))*x[57] == 0)
    m.Equation(x[16]
        - (1.1550874808901*x[6]**2 - 1.1550874808901*(x[6]*x[5]*m.cos(x[51] - x[50]))
        + 9.78427042636317*(x[6]*x[5]*m.sin(x[51] - x[50])))*x[57] == 0)
    m.Equation(x[17] - 16*(x[7]*x[1]*m.sin(x[52] - x[46])*x[58]) == 0)
    m.Equation(x[18] - 16*(x[1]*x[7]*m.sin(x[46] - x[52])*x[58]) == 0)
    m.Equation(x[19]
        - (1.94219124871473*x[3]**2 - 1.94219124871473*(x[3]*x[4]*m.cos(x[48] - x[49]))
        + 10.5106820518679*(x[3]*x[4]*m.sin(x[48] - x[49])))*x[59] == 0)
    m.Equation(x[20]
        - (1.94219124871473*x[4]**2 - 1.94219124871473*(x[4]*x[3]*m.cos(x[49] - x[48]))
        + 10.5106820518679*(x[4]*x[3]*m.sin(x[49] - x[48])))*x[59] == 0)
    m.Equation(x[21] - 17.3611111111111*(x[0]*x[3]*m.sin(x[45] - x[48])*x[60]) == 0)
    m.Equation(x[22] - 17.3611111111111*(x[3]*x[0]*m.sin(x[48] - x[45])*x[60]) == 0)
    m.Equation(x[23]
        - (1.36518771331058*x[8]**2 - 1.36518771331058*(x[8]*x[3]*m.cos(x[53] - x[48]))
        + 11.6040955631399*(x[8]*x[3]*m.sin(x[53] - x[48])))*x[61] == 0)
    m.Equation(x[24]
        - (1.36518771331058*x[3]**2 - 1.36518771331058*(x[3]*x[8]*m.cos(x[48] - x[53]))
        + 11.6040955631399*(x[3]*x[8]*m.sin(x[48] - x[53])))*x[61] == 0)
    m.Equation(x[25]
        - (1.18760437929115*x[7]**2 - 1.18760437929115*(x[7]*x[8]*m.cos(x[52] - x[53]))
        + 5.97513453330859*(x[7]*x[8]*m.sin(x[52] - x[53])))*x[62] == 0)
    m.Equation(x[26]
        - (1.18760437929115*x[8]**2 - 1.18760437929115*(x[8]*x[7]*m.cos(x[53] - x[52]))
        + 5.97513453330859*(x[8]*x[7]*m.sin(x[53] - x[52])))*x[62] == 0)
    m.Equation(x[27] - (17.0648464163823*x[2]**2 - 17.0648464163823*(x[2]*x[5]*m.cos(x[47] - x[50])))*x[54] == 0)
    m.Equation(x[28] - (17.0648464163823*x[5]**2 - 17.0648464163823*(x[5]*x[2]*m.cos(x[50] - x[47])))*x[54] == 0)
    m.Equation(x[29]
        - (13.6234785969084*x[6]**2 - 13.6979785969084*(x[6]*x[7]*m.cos(x[51] - x[52]))
        - 1.61712247324614*(x[6]*x[7]*m.sin(x[51] - x[52])))*x[55] == 0)
    m.Equation(x[30]
        - (13.6234785969084*x[7]**2 - 13.6979785969084*(x[7]*x[6]*m.cos(x[52] - x[51]))
        - 1.61712247324614*(x[7]*x[6]*m.sin(x[52] - x[51])))*x[55] == 0)
    m.Equation(x[31]
        - (5.40924496236153*x[4]**2 - 5.58824496236153*(x[4]*x[5]*m.cos(x[49] - x[50]))
        - 1.28200913842411*(x[4]*x[5]*m.sin(x[49] - x[50])))*x[56] == 0)
    m.Equation(x[32]
        - (5.40924496236153*x[5]**2 - 5.58824496236153*(x[5]*x[4]*m.cos(x[50] - x[49]))
        - 1.28200913842411*(x[5]*x[4]*m.sin(x[50] - x[49])))*x[56] == 0)
    m.Equation(x[33]
        - (9.67977042636317*x[5]**2 - 9.78427042636317*(x[5]*x[6]*m.cos(x[50] - x[51]))
        - 1.1550874808901*(x[5]*x[6]*m.sin(x[50] - x[51])))*x[57] == 0)
    m.Equation(x[34]
        - (9.67977042636317*x[6]**2 - 9.78427042636317*(x[6]*x[5]*m.cos(x[51] - x[50]))
        - 1.1550874808901*(x[6]*x[5]*m.sin(x[51] - x[50])))*x[57] == 0)
    m.Equation(x[35] - (16*x[7]**2 - 16*(x[7]*x[1]*m.cos(x[52] - x[46])))*x[58] == 0)
    m.Equation(x[36] - (16*x[1]**2 - 16*(x[1]*x[7]*m.cos(x[46] - x[52])))*x[58] == 0)
    m.Equation(x[37]
        - (10.4316820518679*x[3]**2 - 10.5106820518679*(x[3]*x[4]*m.cos(x[48] - x[49]))
        - 1.94219124871473*(x[3]*x[4]*m.sin(x[48] - x[49])))*x[59] == 0)
    m.Equation(x[38]
        - (10.4316820518679*x[4]**2 - 10.5106820518679*(x[4]*x[3]*m.cos(x[49] - x[48]))
        - 1.94219124871473*(x[4]*x[3]*m.sin(x[49] - x[48])))*x[59] == 0)
    m.Equation(x[39] - (17.3611111111111*x[0]**2 - 17.3611111111111*(x[0]*x[3]*m.cos(x[45] - x[48])))*x[60] == 0)
    m.Equation(x[40] - (17.3611111111111*x[3]**2 - 17.3611111111111*(x[3]*x[0]*m.cos(x[48] - x[45])))*x[60] == 0)
    m.Equation(x[41]
        - (11.5160955631399*x[8]**2 - 11.6040955631399*(x[8]*x[3]*m.cos(x[53] - x[48]))
        - 1.36518771331058*(x[8]*x[3]*m.sin(x[53] - x[48])))*x[61] == 0)
    m.Equation(x[42]
        - (11.5160955631399*x[3]**2 - 11.6040955631399*(x[3]*x[8]*m.cos(x[48] - x[53]))
        - 1.36518771331058*(x[3]*x[8]*m.sin(x[48] - x[53])))*x[61] == 0)
    m.Equation(x[43]
        - (5.82213453330859*x[7]**2 - 5.97513453330859*(x[7]*x[8]*m.cos(x[52] - x[53]))
        - 1.18760437929115*(x[7]*x[8]*m.sin(x[52] - x[53])))*x[62] == 0)
    m.Equation(x[44]
        - (5.82213453330859*x[8]**2 - 5.97513453330859*(x[8]*x[7]*m.cos(x[53] - x[52]))
        - 1.18760437929115*(x[8]*x[7]*m.sin(x[53] - x[52])))*x[62] == 0)
    m.Equation(x[9]**2 + x[27]**2 <= 9)
    m.Equation(x[10]**2 + x[28]**2 <= 9)
    m.Equation(x[11]**2 + x[29]**2 <= 6.25)
    m.Equation(x[12]**2 + x[30]**2 <= 6.25)
    m.Equation(x[13]**2 + x[31]**2 <= 2.25)
    m.Equation(x[14]**2 + x[32]**2 <= 2.25)
    m.Equation(x[15]**2 + x[33]**2 <= 2.25)
    m.Equation(x[16]**2 + x[34]**2 <= 2.25)
    m.Equation(x[17]**2 + x[35]**2 <= 6.25)
    m.Equation(x[18]**2 + x[36]**2 <= 6.25)
    m.Equation(x[19]**2 + x[37]**2 <= 6.25)
    m.Equation(x[20]**2 + x[38]**2 <= 6.25)
    m.Equation(x[21]**2 + x[39]**2 <= 6.25)
    m.Equation(x[22]**2 + x[40]**2 <= 6.25)
    m.Equation(x[23]**2 + x[41]**2 <= 6.25)
    m.Equation(x[24]**2 + x[42]**2 <= 6.25)
    m.Equation(x[25]**2 + x[43]**2 <= 6.25)
    m.Equation(x[26]**2 + x[44]**2 <= 6.25)
    m.Equation(x[63] <= 2.5)
    m.Equation(x[64] <= 3)
    m.Equation(x[65] <= 2.7)
    m.Equation(x[63] >= 0.1)
    m.Equation(x[64] >= 0.1)
    m.Equation(x[65] >= 0.1)
    m.Equation(x[66] <= 3)
    m.Equation(x[67] <= 3)
    m.Equation(x[68] <= 3)
    m.Equation(x[66] >= -3)
    m.Equation(x[67] >= -3)
    m.Equation(x[68] >= -3)
    m.Equation(x[0] <= 1.1)
    m.Equation(x[1] <= 1.1)
    m.Equation(x[2] <= 1.1)
    m.Equation(x[3] <= 1.1)
    m.Equation(x[4] <= 1.1)
    m.Equation(x[5] <= 1.1)
    m.Equation(x[6] <= 1.1)
    m.Equation(x[7] <= 1.1)
    m.Equation(x[8] <= 1.1)
    m.Equation(x[0] >= 0.9)
    m.Equation(x[1] >= 0.9)
    m.Equation(x[2] >= 0.9)
    m.Equation(x[3] >= 0.9)
    m.Equation(x[4] >= 0.9)
    m.Equation(x[5] >= 0.9)
    m.Equation(x[6] >= 0.9)
    m.Equation(x[7] >= 0.9)
    m.Equation(x[8] >= 0.9)
    m.Equation(x[47] - x[50] >= -0.26)
    m.Equation(x[50] - x[47] >= -0.26)
    m.Equation(x[51] - x[52] >= -0.26)
    m.Equation(x[52] - x[51] >= -0.26)
    m.Equation(x[49] - x[50] >= -0.26)
    m.Equation(x[50] - x[49] >= -0.26)
    m.Equation(x[50] - x[51] >= -0.26)
    m.Equation(x[51] - x[50] >= -0.26)
    m.Equation(x[52] - x[46] >= -0.26)
    m.Equation(x[46] - x[52] >= -0.26)
    m.Equation(x[48] - x[49] >= -0.26)
    m.Equation(x[49] - x[48] >= -0.26)
    m.Equation(x[45] - x[48] >= -0.26)
    m.Equation(x[48] - x[45] >= -0.26)
    m.Equation(x[53] - x[48] >= -0.26)
    m.Equation(x[48] - x[53] >= -0.26)
    m.Equation(x[52] - x[53] >= -0.26)
    m.Equation(x[53] - x[52] >= -0.26)
    m.Equation(x[47] - x[50] <= 0.26)
    m.Equation(x[50] - x[47] <= 0.26)
    m.Equation(x[51] - x[52] <= 0.26)
    m.Equation(x[52] - x[51] <= 0.26)
    m.Equation(x[49] - x[50] <= 0.26)
    m.Equation(x[50] - x[49] <= 0.26)
    m.Equation(x[50] - x[51] <= 0.26)
    m.Equation(x[51] - x[50] <= 0.26)
    m.Equation(x[52] - x[46] <= 0.26)
    m.Equation(x[46] - x[52] <= 0.26)
    m.Equation(x[48] - x[49] <= 0.26)
    m.Equation(x[49] - x[48] <= 0.26)
    m.Equation(x[45] - x[48] <= 0.26)
    m.Equation(x[48] - x[45] <= 0.26)
    m.Equation(x[53] - x[48] <= 0.26)
    m.Equation(x[48] - x[53] <= 0.26)
    m.Equation(x[52] - x[53] <= 0.26)
    m.Equation(x[53] - x[52] <= 0.26)
    m.Equation(x[45] == 0)
    m.Equation(x[21] - x[63] == 0)
    m.Equation(x[18] - x[64] == 0)
    m.Equation(x[9] - x[65] == 0)
    m.Equation(x[39] - x[66] == 0)
    m.Equation(x[36] - x[67] == 0)
    m.Equation(x[27] - x[68] == 0)
    m.Equation(x[19] + x[22] + x[24] == 0)
    m.Equation(x[13] + x[20] == -0.9)
    m.Equation(x[10] + x[14] + x[15] == 0)
    m.Equation(x[11] + x[16] == -1)
    m.Equation(x[12] + x[17] + x[25] == 0)
    m.Equation(x[23] + x[26] == -1.25)
    m.Equation(x[37] + x[40] + x[42] == 0)
    m.Equation(x[31] + x[38] == -0.3)
    m.Equation(x[28] + x[32] + x[33] == 0)
    m.Equation(x[29] + x[34] == -0.35)
    m.Equation(x[30] + x[35] + x[43] == 0)
    m.Equation(x[41] + x[44] == -0.5)
    m.Minimize(1100*x[63]**2 + 500*x[63] + 850*x[64]**2 + 120*x[64] + 1225*x[65]**2 + 100*x[65] + 1085)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
