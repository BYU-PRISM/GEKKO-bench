"""graphpart_2g-0044-1601

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  48 variables (48 integer), 16 equations, 0 slacks
Model:        48 variables, 16 constraints (16 equalities), 48 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -954077.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_2g-0044-1601.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(48)]
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Equation(x[3] + x[4] + x[5] == 1)
    m.Equation(x[6] + x[7] + x[8] == 1)
    m.Equation(x[9] + x[10] + x[11] == 1)
    m.Equation(x[12] + x[13] + x[14] == 1)
    m.Equation(x[15] + x[16] + x[17] == 1)
    m.Equation(x[18] + x[19] + x[20] == 1)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(x[24] + x[25] + x[26] == 1)
    m.Equation(x[27] + x[28] + x[29] == 1)
    m.Equation(x[30] + x[31] + x[32] == 1)
    m.Equation(x[33] + x[34] + x[35] == 1)
    m.Equation(x[36] + x[37] + x[38] == 1)
    m.Equation(x[39] + x[40] + x[41] == 1)
    m.Equation(x[42] + x[43] + x[44] == 1)
    m.Equation(x[45] + x[46] + x[47] == 1)
    t0 = m.Intermediate(13960*(x[0]*x[3]) + 132180*(x[0]*x[9]) - 45455*(x[0]*x[12]) + 21397*(x[0]*x[36]) + 13960*(x[1]*x[4])
        + 132180*(x[1]*x[10]) - 45455*(x[1]*x[13]) + 21397*(x[1]*x[37]) + 13960*(x[2]*x[5])
        + 132180*(x[2]*x[11]) - 45455*(x[2]*x[14]) + 21397*(x[2]*x[38]) - 30411*(x[3]*x[6])
        - 101527*(x[3]*x[15]) - 8896*(x[3]*x[39]) - 30411*(x[4]*x[7]) - 101527*(x[4]*x[16])
        - 8896*(x[4]*x[40]) - 30411*(x[5]*x[8]) - 101527*(x[5]*x[17]) - 8896*(x[5]*x[41])
        - 122332*(x[6]*x[9]) + 30058*(x[6]*x[18]) + 33114*(x[6]*x[42]) - 122332*(x[7]*x[10])
        + 30058*(x[7]*x[19]) + 33114*(x[7]*x[43]) - 122332*(x[8]*x[11]) + 30058*(x[8]*x[20])
        + 33114*(x[8]*x[44]) - 13676*(x[9]*x[21]) + 124553*(x[9]*x[45]) - 13676*(x[10]*x[22])
        + 124553*(x[10]*x[46]) - 13676*(x[11]*x[23]) + 124553*(x[11]*x[47]) + 17153*(x[12]*x[15])
        + 73691*(x[12]*x[21]) - 32022*(x[12]*x[24]) + 17153*(x[13]*x[16]) + 73691*(x[13]*x[22])
        - 32022*(x[13]*x[25]) + 17153*(x[14]*x[17]) + 73691*(x[14]*x[23]) - 32022*(x[14]*x[26])
        - 106129*(x[15]*x[18]) - 101395*(x[15]*x[27]) - 106129*(x[16]*x[19]) - 101395*(x[16]*x[28])
        - 106129*(x[17]*x[20]) - 101395*(x[17]*x[29]) - 10958*(x[18]*x[21]) - 41751*(x[18]*x[30])
        - 10958*(x[19]*x[22]) - 41751*(x[19]*x[31]) - 10958*(x[20]*x[23]) - 41751*(x[20]*x[32])
        - 30446*(x[21]*x[33]) - 30446*(x[22]*x[34]) - 30446*(x[23]*x[35]) + 94519*(x[24]*x[27])
        + 44613*(x[24]*x[33]) + 70141*(x[24]*x[36]) + 94519*(x[25]*x[28]) + 44613*(x[25]*x[34])
        + 70141*(x[25]*x[37]) + 94519*(x[26]*x[29]) + 44613*(x[26]*x[35]) + 70141*(x[26]*x[38])
        + 73611*(x[27]*x[30]) - 54792*(x[27]*x[39]) + 73611*(x[28]*x[31]) - 54792*(x[28]*x[40])
        + 73611*(x[29]*x[32]) - 54792*(x[29]*x[41]) + 57663*(x[30]*x[33]) - 147596*(x[30]*x[42])
        + 57663*(x[31]*x[34]) - 147596*(x[31]*x[43]) + 57663*(x[32]*x[35]))
    t1 = m.Intermediate(70863*(x[33]*x[45]) - 147596*(x[32]*x[44]) + 70863*(x[34]*x[46]) + 70863*(x[35]*x[47])
        + 24474*(x[36]*x[39]) - 178500*(x[36]*x[45]) + 24474*(x[37]*x[40]) - 178500*(x[37]*x[46])
        + 24474*(x[38]*x[41]) - 178500*(x[38]*x[47]) + 118713*(x[39]*x[42]) + 118713*(x[40]*x[43])
        + 118713*(x[41]*x[44]) + 34279*(x[42]*x[45]) + 34279*(x[43]*x[46]) + 34279*(x[44]*x[47]))
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
