"""graphpart_2pm-0044-0044

Set:          X2, MINLPLib
Application:  Graph Partitioning
Type:         MIQP, minimize
Solver size:  48 variables (48 integer), 16 equations, 0 slacks
Model:        48 variables, 16 constraints (16 equalities), 48 linear or quadratic nonzeros
Features:     nonconvex; pure binary; equality constraints only
Reference:    -13.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       graphpart_2pm-0044-0044.nl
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
    t0 = m.Intermediate(x[0]*x[12] - x[0]*x[3] - x[0]*x[9] + x[0]*x[36] - x[1]*x[4] - x[1]*x[10] + x[1]*x[13] + x[1]*x[37]
        - x[2]*x[5] - x[2]*x[11] + x[2]*x[14] + x[2]*x[38] + x[3]*x[6] + x[3]*x[15] - x[3]*x[39]
        + x[4]*x[7] + x[4]*x[16] - x[4]*x[40] + x[5]*x[8] + x[5]*x[17] - x[5]*x[41] - x[6]*x[9]
        + x[6]*x[18] + x[6]*x[42] - x[7]*x[10] + x[7]*x[19] + x[7]*x[43] - x[8]*x[11] + x[8]*x[20]
        + x[8]*x[44] - x[9]*x[21] + x[9]*x[45] - x[10]*x[22] + x[10]*x[46] - x[11]*x[23] + x[11]*x[47]
        - x[12]*x[15] + x[12]*x[21] - x[12]*x[24] - x[13]*x[16] + x[13]*x[22] - x[13]*x[25] - x[14]*x[17]
        + x[14]*x[23] - x[14]*x[26] - x[15]*x[18] + x[15]*x[27] - x[16]*x[19] + x[16]*x[28] - x[17]*x[20]
        + x[17]*x[29] + x[18]*x[21] - x[18]*x[30] + x[19]*x[22] - x[19]*x[31] + x[20]*x[23] - x[20]*x[32]
        - x[21]*x[33] - x[22]*x[34] - x[23]*x[35] + x[24]*x[27] + x[24]*x[33] - x[24]*x[36] + x[25]*x[28]
        + x[25]*x[34] - x[25]*x[37] + x[26]*x[29] + x[26]*x[35] - x[26]*x[38] + x[27]*x[30] + x[27]*x[39]
        + x[28]*x[31] + x[28]*x[40] + x[29]*x[32] + x[29]*x[41] - x[30]*x[33] - x[30]*x[42] - x[31]*x[34]
        - x[31]*x[43] - x[32]*x[35])
    t1 = m.Intermediate(x[36]*x[39] - x[32]*x[44] - x[33]*x[45] - x[34]*x[46] - x[35]*x[47] - x[36]*x[45] + x[37]*x[40]
        - x[37]*x[46] + x[38]*x[41] - x[38]*x[47] - x[39]*x[42] - x[40]*x[43] - x[41]*x[44] + x[42]*x[45]
        + x[43]*x[46] + x[44]*x[47])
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
