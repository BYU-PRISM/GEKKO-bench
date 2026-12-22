"""bqp50-4

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  49 variables (49 integer), 0 equations, 0 slacks
Model:        49 variables, 0 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -3544.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(49)]
    t0 = m.Intermediate(56*x[13] - 53*x[15] + 69*x[45] + 60*x[48] + 146*(x[0]*x[5]) - 140*(x[0]*x[7]) + 196*(x[0]*x[23])
        - 54*(x[0]*x[44]) - 44*(x[1]*x[4]) + 184*(x[1]*x[17]) + 146*(x[1]*x[20]) - 194*(x[1]*x[25])
        + 192*(x[1]*x[32]) + 34*(x[1]*x[44]) - 128*(x[1]*x[48]) - 116*(x[2]*x[3]) - 20*(x[2]*x[5])
        + 148*(x[2]*x[9]) + 22*(x[2]*x[10]) + 102*(x[2]*x[36]) - 184*(x[2]*x[38]) - 6*(x[3]*x[14])
        - 18*(x[3]*x[17]) - 6*(x[3]*x[22]) - 48*(x[3]*x[24]) + 176*(x[4]*x[18]) + 182*(x[4]*x[36])
        + 150*(x[4]*x[48]) - 32*(x[5]*x[6]) + 26*(x[5]*x[10]) + 64*(x[5]*x[16]) - 132*(x[5]*x[30])
        - 94*(x[5]*x[35]) + 120*(x[5]*x[43]) - 30*(x[5]*x[47]) - 70*(x[6]*x[8]) + 196*(x[6]*x[20])
        - 86*(x[6]*x[26]) - 46*(x[6]*x[27]) + 186*(x[6]*x[39]) - 58*(x[6]*x[42]) - 68*(x[7]*x[10])
        + 172*(x[7]*x[14]) - 36*(x[7]*x[23]) + 64*(x[7]*x[27]) - 138*(x[7]*x[31]) - 164*(x[7]*x[40])
        + 192*(x[8]*x[25]) - 182*(x[9]*x[29]) - 66*(x[9]*x[31]) - 86*(x[10]*x[17]) - 4*(x[10]*x[36])
        - 94*(x[10]*x[45]) - 144*(x[10]*x[46]) - 170*(x[11]*x[17]) + 172*(x[11]*x[43]) - 140*(x[11]*x[48])
        - 136*(x[12]*x[26]) - 144*(x[12]*x[36]) - 66*(x[12]*x[40]) - 34*(x[13]*x[22]) - 12*(x[13]*x[37])
        + 10*(x[13]*x[43]) - 198*(x[14]*x[24]) + 80*(x[14]*x[27]) + 78*(x[14]*x[29]) + 102*(x[14]*x[31])
        - 48*(x[15]*x[23]) - 116*(x[15]*x[32]) - 172*(x[16]*x[31]) - 176*(x[16]*x[46]) + 44*(x[17]*x[21])
        - 60*(x[17]*x[30]) - 16*(x[17]*x[37]) - 8*(x[18]*x[44]) + 166*(x[19]*x[48]) + 98*(x[20]*x[23])
        + 108*(x[20]*x[24]) + 132*(x[20]*x[25]) - 116*(x[22]*x[27]))
    t1 = m.Intermediate(158*(x[22]*x[40]) + 94*(x[22]*x[41]) - 138*(x[22]*x[46]) + 22*(x[22]*x[48]) + 164*(x[23]*x[41])
        - 118*(x[24]*x[30]) + 122*(x[24]*x[47]) - 118*(x[25]*x[33]) + 24*(x[25]*x[34]) - 124*(x[25]*x[36])
        - 110*(x[25]*x[38]) - 54*(x[25]*x[41]) + 30*(x[25]*x[47]) - 184*(x[26]*x[30]) + 190*(x[27]*x[32])
        + 48*(x[27]*x[38]) - 20*(x[27]*x[41]) - 40*(x[27]*x[45]) - 116*(x[28]*x[38]) + 148*(x[29]*x[31])
        - 128*(x[29]*x[32]) - 8*(x[29]*x[34]) - 176*(x[29]*x[36]) - 36*(x[29]*x[39]) + 58*(x[29]*x[43])
        + 92*(x[29]*x[44]) + 136*(x[30]*x[32]) - 70*(x[31]*x[46]) - 106*(x[33]*x[40]) + 56*(x[35]*x[46])
        + 10*(x[36]*x[38]) + 90*(x[37]*x[42]) + 88*(x[38]*x[43]) - 42*(x[39]*x[47]) + 136*(x[39]*x[48]))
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
