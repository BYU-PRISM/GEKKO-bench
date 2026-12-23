"""bqp50-7

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  50 variables (50 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -4520.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    t0 = m.Intermediate(79*x[44] - 52*x[19] - 95*x[22] - 126*(x[0]*x[6]) - 76*(x[0]*x[20]) - 114*(x[0]*x[29]) + 68*(x[0]*x[44])
        - 140*(x[1]*x[11]) - 86*(x[1]*x[29]) + 140*(x[1]*x[42]) + 174*(x[1]*x[46]) - 140*(x[1]*x[49])
        - 10*(x[2]*x[17]) - 194*(x[2]*x[21]) - 118*(x[2]*x[34]) + 122*(x[3]*x[15]) - 66*(x[3]*x[17])
        - 26*(x[3]*x[18]) - 146*(x[3]*x[31]) - 106*(x[3]*x[37]) + 112*(x[4]*x[9]) - 90*(x[4]*x[13])
        - 142*(x[4]*x[14]) + 18*(x[4]*x[20]) + 138*(x[4]*x[23]) + 78*(x[4]*x[26]) - 86*(x[4]*x[34])
        - 84*(x[5]*x[18]) - 42*(x[5]*x[29]) - 26*(x[5]*x[34]) + 188*(x[6]*x[17]) + 110*(x[6]*x[22])
        - 182*(x[6]*x[23]) - 12*(x[6]*x[24]) + 8*(x[6]*x[28]) - 110*(x[6]*x[48]) + 128*(x[7]*x[17])
        - 140*(x[7]*x[21]) - 86*(x[7]*x[40]) + 120*(x[7]*x[42]) + 194*(x[8]*x[12]) + 80*(x[8]*x[27])
        + 108*(x[8]*x[33]) - 96*(x[8]*x[36]) + 110*(x[9]*x[16]) + 104*(x[9]*x[17]) + 124*(x[9]*x[18])
        - 172*(x[9]*x[19]) + 112*(x[9]*x[22]) - 52*(x[9]*x[25]) + 144*(x[9]*x[31]) + 22*(x[9]*x[32])
        - 138*(x[9]*x[37]) + 68*(x[9]*x[41]) - 154*(x[9]*x[43]) + 14*(x[10]*x[13]) - 72*(x[10]*x[20])
        - 144*(x[10]*x[21]) + 190*(x[10]*x[32]) + 150*(x[10]*x[34]) - 50*(x[10]*x[44]) + 68*(x[11]*x[23])
        + 40*(x[11]*x[36]) + 16*(x[11]*x[43]) + 84*(x[11]*x[44]) - 6*(x[11]*x[49]) - 162*(x[12]*x[19])
        + 66*(x[12]*x[36]) - 10*(x[12]*x[38]) - 32*(x[13]*x[14]) + 198*(x[13]*x[21]) + 4*(x[13]*x[22])
        + 170*(x[13]*x[36]) + 116*(x[13]*x[47]) - 102*(x[14]*x[28]) - 68*(x[15]*x[19]) + 10*(x[15]*x[27])
        - 148*(x[15]*x[44]) - 192*(x[15]*x[47]) + 18*(x[16]*x[26]))
    t1 = m.Intermediate(6*(x[16]*x[36]) + 76*(x[17]*x[19]) + 116*(x[17]*x[30]) - 88*(x[18]*x[22]) - 66*(x[18]*x[36])
        - 132*(x[19]*x[25]) - 138*(x[19]*x[37]) + 160*(x[20]*x[30]) + 102*(x[20]*x[32])
        - 154*(x[20]*x[47]) - 138*(x[21]*x[29]) + 44*(x[21]*x[47]) + 56*(x[21]*x[49]) - 88*(x[22]*x[31])
        - 34*(x[22]*x[35]) + 70*(x[22]*x[42]) - 134*(x[22]*x[46]) + 28*(x[23]*x[31]) - 128*(x[23]*x[38])
        + 178*(x[23]*x[39]) + 14*(x[23]*x[41]) - 186*(x[24]*x[30]) - 94*(x[24]*x[38]) + 106*(x[24]*x[41])
        - 180*(x[24]*x[43]) + 80*(x[25]*x[49]) - 158*(x[26]*x[32]) - 68*(x[27]*x[46]) + 112*(x[28]*x[29])
        - 180*(x[28]*x[36]) + 152*(x[28]*x[45]) - 132*(x[28]*x[49]) - 134*(x[29]*x[34]) - 54*(x[30]*x[31])
        - 176*(x[30]*x[40]) + 30*(x[33]*x[38]) - 118*(x[35]*x[43]) - 96*(x[35]*x[44]) - 36*(x[37]*x[44])
        - 144*(x[37]*x[47]) + 198*(x[38]*x[48]) - 66*(x[39]*x[44]) - 28*(x[39]*x[46]) - 64*(x[43]*x[44])
        + 102*(x[45]*x[49]) - 30*(x[46]*x[47]) - 138*(x[48]*x[49]))
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
