"""bqp50-2

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  49 variables (49 integer), 0 equations, 0 slacks
Model:        49 variables, 0 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -3702.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(49)]
    t0 = m.Intermediate(29*x[5] + 48*x[43] + 15*x[44] - 166*(x[0]*x[5]) + 112*(x[0]*x[18]) - 92*(x[0]*x[37]) + 164*(x[1]*x[5])
        + 188*(x[1]*x[13]) + 64*(x[1]*x[23]) - 30*(x[1]*x[30]) - 60*(x[1]*x[40]) - 28*(x[1]*x[48])
        + 74*(x[2]*x[8]) + 144*(x[2]*x[11]) + 126*(x[2]*x[14]) - 36*(x[2]*x[23]) + 164*(x[2]*x[44])
        - 56*(x[2]*x[47]) - 170*(x[3]*x[4]) - 194*(x[3]*x[5]) - 20*(x[3]*x[8]) + 110*(x[3]*x[23])
        + 16*(x[3]*x[27]) + 20*(x[3]*x[29]) - 116*(x[3]*x[36]) - 96*(x[3]*x[39]) - 98*(x[3]*x[41])
        + 134*(x[3]*x[45]) + 90*(x[4]*x[6]) + 150*(x[4]*x[18]) - 72*(x[4]*x[23]) + 122*(x[4]*x[28])
        - 6*(x[4]*x[35]) - 196*(x[4]*x[40]) - 80*(x[4]*x[43]) + 66*(x[5]*x[18]) + 72*(x[5]*x[26])
        - 32*(x[6]*x[16]) + 4*(x[6]*x[34]) - 84*(x[7]*x[18]) + 126*(x[8]*x[10]) - 172*(x[8]*x[13])
        - 20*(x[8]*x[18]) - 172*(x[8]*x[19]) + 46*(x[8]*x[22]) - 138*(x[8]*x[34]) + 134*(x[8]*x[42])
        + 172*(x[8]*x[43]) - 180*(x[8]*x[48]) - 8*(x[9]*x[10]) - 180*(x[10]*x[26]) + 14*(x[10]*x[34])
        - 24*(x[11]*x[14]) - 180*(x[11]*x[21]) - 20*(x[11]*x[29]) - 154*(x[12]*x[17]) + 24*(x[12]*x[22])
        - 94*(x[12]*x[23]) - 178*(x[12]*x[40]) + 168*(x[12]*x[42]) - 68*(x[13]*x[18]) - 134*(x[13]*x[23])
        - 172*(x[14]*x[20]) + 24*(x[14]*x[26]) + 156*(x[14]*x[31]) - 18*(x[14]*x[41]) + 146*(x[14]*x[43])
        + 182*(x[14]*x[44]) - 32*(x[15]*x[26]) - 54*(x[15]*x[40]) + 108*(x[15]*x[46]) + 78*(x[16]*x[43])
        + 62*(x[17]*x[24]) - 32*(x[17]*x[28]) + 136*(x[17]*x[37]) + 78*(x[17]*x[45]) + 58*(x[17]*x[47])
        - 4*(x[18]*x[20]) + 162*(x[18]*x[31]) + 18*(x[18]*x[34]))
    t1 = m.Intermediate(26*(x[19]*x[27]) + 58*(x[19]*x[34]) - 166*(x[19]*x[38]) + 36*(x[19]*x[46]) - 168*(x[20]*x[37])
        + 118*(x[20]*x[39]) - 178*(x[20]*x[46]) + 186*(x[20]*x[48]) - 134*(x[21]*x[47])
        + 162*(x[22]*x[34]) - 90*(x[22]*x[37]) - 108*(x[23]*x[34]) - 148*(x[24]*x[28]) + 192*(x[24]*x[37])
        + 142*(x[24]*x[44]) - 8*(x[25]*x[35]) + 152*(x[25]*x[43]) - 82*(x[25]*x[44]) + 146*(x[28]*x[40])
        - 198*(x[29]*x[41]) + 80*(x[30]*x[32]) - 186*(x[30]*x[41]) - 158*(x[31]*x[38]) - 134*(x[31]*x[48])
        - 164*(x[32]*x[36]) + 174*(x[32]*x[37]) - 100*(x[33]*x[35]) - 34*(x[33]*x[37]) + 144*(x[34]*x[35])
        - 156*(x[34]*x[36]) + 52*(x[34]*x[39]) + 124*(x[34]*x[41]) - 30*(x[34]*x[46]) - 130*(x[35]*x[44])
        + 178*(x[35]*x[48]) + 162*(x[37]*x[38]) + 96*(x[37]*x[41]) - 34*(x[39]*x[42]) - 158*(x[39]*x[43])
        - 158*(x[39]*x[46]) - 142*(x[42]*x[47]) - 100*(x[45]*x[48]) - 60*(x[47]*x[48]))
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
