"""sporttournament12

Set:          X2, MINLPLib
Application:  Sports Tournament
Type:         MINLP, maximize
Solver size:  68 variables (66 integer), 1 equation, 1 slack
Model:        67 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; quadratic constraints
Reference:    68.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       sporttournament12.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(66)]
    x.append(m.Var(0))
    t0 = m.Intermediate(x[66] + 2*(x[0]*x[15]) - 2*x[0] - 4*x[15] + 2*(x[0]*x[47]) + 2*(x[0]*x[48]) - 2*(x[0]*x[53])
        + 2*(x[1]*x[3]) - 2*x[1] - 2*x[3] + 2*(x[1]*x[44]) - 4*x[44] + 2*(x[2]*x[7]) - 2*x[2] - 4*x[7]
        + 2*(x[2]*x[37]) - 2*x[37] - 2*(x[2]*x[49]) + 2*(x[2]*x[59]) + 2*(x[3]*x[4]) - 2*x[4]
        + 2*(x[3]*x[9]) - 4*x[9] - 2*(x[3]*x[60]) + 2*(x[4]*x[10]) - 4*x[10] + 2*(x[5]*x[6]) - 2*x[5]
        - 2*x[6] + 2*(x[5]*x[12]) - 2*x[12] + 2*(x[6]*x[7]) + 2*(x[6]*x[21]) - 2*x[21] - 2*(x[6]*x[62])
        + 2*(x[7]*x[8]) - 4*x[8] + 2*(x[7]*x[51]) + 2*(x[8]*x[24]) + 2*x[24] + 2*(x[8]*x[35]) - 2*x[35]
        + 2*(x[8]*x[49]) + 2*(x[9]*x[19]) - 4*x[19] + 2*(x[9]*x[29]) - 2*x[29] + 2*(x[9]*x[61])
        + 2*(x[10]*x[11]) - 2*x[11] + 2*(x[10]*x[18]) - 4*x[18] + 2*(x[10]*x[60]) + 2*(x[11]*x[19])
        + 2*(x[12]*x[35]) + 2*(x[12]*x[54]) - 2*(x[12]*x[57]) + 2*(x[13]*x[35]) + 2*x[13]
        - 2*(x[13]*x[54]) - 2*(x[13]*x[59]) - 2*(x[13]*x[63]) + 2*(x[14]*x[15]) + 2*x[14]
        - 2*(x[14]*x[22]) - 2*x[22] - 2*(x[14]*x[55]) - 2*(x[14]*x[64]) + 2*(x[15]*x[16]) - 2*x[16]
        + 2*(x[15]*x[37]) + 2*(x[16]*x[17]) - 4*x[17] + 2*(x[16]*x[26]) - 2*x[26] - 2*(x[16]*x[61])
        + 2*(x[17]*x[18]) + 2*(x[17]*x[40]) - 2*x[40] + 2*(x[17]*x[60]))
    t1 = m.Intermediate(2*(x[18]*x[31]) - 4*x[31] + 2*(x[18]*x[41]) - 2*x[41] + 2*(x[19]*x[20]) - 2*x[20] + 2*(x[19]*x[30])
        - 2*x[30] + 2*(x[20]*x[31]) + 2*(x[21]*x[22]) + 2*(x[21]*x[23]) - 2*x[23] - 2*(x[21]*x[56])
        + 2*(x[22]*x[25]) - 2*x[25] + 2*(x[22]*x[57]) + 2*(x[23]*x[25]) + 2*(x[23]*x[37])
        - 2*(x[23]*x[65]) - 2*(x[24]*x[26]) - 2*(x[24]*x[36]) - 2*x[36] - 2*(x[24]*x[58])
        + 2*(x[25]*x[26]) - 2*(x[25]*x[53]) + 2*(x[26]*x[28]) - 4*x[28] - 2*(x[27]*x[29]) - 2*x[27]
        + 2*(x[27]*x[48]) + 2*(x[27]*x[55]) + 2*(x[27]*x[58]) + 2*(x[28]*x[29]) + 2*(x[28]*x[39])
        - 2*x[39] + 2*(x[28]*x[61]) + 2*(x[29]*x[30]) + 2*(x[30]*x[43]) - 2*x[43] - 2*(x[30]*x[48])
        + 2*(x[31]*x[32]) - 2*x[32] + 2*(x[31]*x[42]) - 2*x[42] + 2*(x[32]*x[43]) - 2*(x[33]*x[51])
        + 2*x[33] - 2*(x[33]*x[56]) - 2*(x[34]*x[52]) + 2*x[34] - 2*(x[34]*x[57]) + 2*(x[34]*x[63])
        - 2*(x[34]*x[65]) - 2*(x[35]*x[64]) + 2*(x[36]*x[38]) - 4*x[38] + 2*(x[36]*x[57])
        + 2*(x[36]*x[59]) - 2*(x[37]*x[39]) + 2*(x[38]*x[39]) + 2*(x[38]*x[53]) + 2*(x[38]*x[64])
        + 2*(x[39]*x[40]) + 2*(x[40]*x[41]) - 2*(x[40]*x[58]) + 2*(x[41]*x[42]) - 2*(x[41]*x[50])
        + 2*(x[42]*x[44]) - 2*(x[42]*x[47]) + 2*(x[43]*x[45]) - 2*x[45] - 2*(x[43]*x[46])
        + 2*(x[44]*x[45]) + 2*(x[44]*x[46]) + 2*(x[46]*x[47]) - 2*(x[46]*x[48]) - 2*(x[47]*x[50])
        - 2*(x[49]*x[55]) + 2*(x[49]*x[58]) + 2*(x[50]*x[53]))
    t2 = m.Intermediate(2*(x[50]*x[55]) + 2*(x[51]*x[52]) - 2*(x[51]*x[59]) + 2*(x[56]*x[62]) + 2*(x[56]*x[65])
        - 2*(x[60]*x[61]) + 2*(x[64]*x[65]))
    m.Equation(t0 + t1 + t2 <= 0)
    m.Maximize(x[66])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
