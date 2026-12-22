"""bqp50-3

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  50 variables (50 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -4626.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    t0 = m.Intermediate(18*x[36] - 6*x[29] - 97*x[40] - 67*x[41] + 120*(x[0]*x[2]) + 118*(x[0]*x[5]) + 104*(x[0]*x[7])
        - 116*(x[0]*x[17]) + 124*(x[0]*x[24]) - 168*(x[0]*x[32]) - 184*(x[0]*x[33]) - 188*(x[0]*x[46])
        + 78*(x[0]*x[48]) + 140*(x[1]*x[18]) - 200*(x[1]*x[23]) + 74*(x[1]*x[33]) + 110*(x[1]*x[40])
        - 138*(x[1]*x[46]) - 164*(x[2]*x[10]) + 36*(x[2]*x[15]) - 124*(x[2]*x[20]) + 170*(x[2]*x[25])
        - 52*(x[2]*x[30]) + 30*(x[2]*x[35]) - 148*(x[3]*x[37]) - 150*(x[3]*x[46]) - 56*(x[4]*x[7])
        - 160*(x[4]*x[9]) - 54*(x[4]*x[10]) + 44*(x[4]*x[21]) - 150*(x[4]*x[32]) + 34*(x[4]*x[35])
        + 142*(x[4]*x[39]) - 122*(x[4]*x[47]) - 146*(x[5]*x[11]) - 184*(x[5]*x[12]) - 150*(x[5]*x[13])
        - 60*(x[5]*x[27]) + 48*(x[5]*x[41]) + 190*(x[5]*x[44]) - 10*(x[6]*x[25]) + 10*(x[6]*x[28])
        - 180*(x[6]*x[45]) + 8*(x[7]*x[14]) + 24*(x[7]*x[18]) - 196*(x[7]*x[22]) + 126*(x[7]*x[45])
        - 2*(x[7]*x[48]) + 122*(x[8]*x[14]) - 164*(x[8]*x[17]) - 64*(x[8]*x[40]) - 200*(x[8]*x[42])
        + 40*(x[8]*x[48]) - 126*(x[9]*x[23]) + 20*(x[9]*x[36]) + 194*(x[9]*x[47]) - 86*(x[10]*x[12])
        + 90*(x[10]*x[41]) + 84*(x[10]*x[44]) - 70*(x[10]*x[47]) + 60*(x[11]*x[16]) + 6*(x[11]*x[38])
        - 16*(x[12]*x[43]) - 26*(x[12]*x[45]) - 28*(x[12]*x[48]) + 30*(x[13]*x[24]) + 38*(x[13]*x[26])
        - 58*(x[13]*x[33]) + 46*(x[13]*x[42]) - 144*(x[13]*x[44]) - 4*(x[14]*x[17]) - 110*(x[14]*x[39])
        - 24*(x[14]*x[45]) - 96*(x[15]*x[17]) - 42*(x[15]*x[25]) + 168*(x[15]*x[48]) + 34*(x[16]*x[27])
        - 54*(x[16]*x[33]) + 114*(x[16]*x[35]) - 14*(x[16]*x[37]))
    t1 = m.Intermediate(154*(x[17]*x[47]) - 42*(x[16]*x[49]) - 168*(x[17]*x[34]) - 112*(x[17]*x[36]) - 56*(x[18]*x[22])
        + 132*(x[18]*x[39]) - 162*(x[18]*x[41]) + 86*(x[19]*x[22]) - 180*(x[19]*x[23]) + 116*(x[19]*x[27])
        + 140*(x[19]*x[31]) + 162*(x[19]*x[32]) - 124*(x[20]*x[38]) - 10*(x[20]*x[39]) - 170*(x[21]*x[35])
        - 200*(x[21]*x[37]) + 66*(x[21]*x[38]) + 126*(x[22]*x[29]) + 146*(x[22]*x[46]) + 98*(x[23]*x[35])
        + 132*(x[23]*x[39]) + 184*(x[23]*x[46]) + 8*(x[24]*x[29]) - 114*(x[25]*x[44]) + 130*(x[26]*x[39])
        + 46*(x[26]*x[44]) + 194*(x[27]*x[39]) - 176*(x[27]*x[45]) - 74*(x[27]*x[48]) + 34*(x[28]*x[29])
        - 168*(x[28]*x[30]) + 10*(x[28]*x[48]) - 32*(x[29]*x[37]) + 42*(x[29]*x[41]) - 108*(x[29]*x[45])
        - 158*(x[30]*x[36]) + 34*(x[30]*x[47]) + 120*(x[30]*x[48]) - 4*(x[31]*x[34]) + 50*(x[31]*x[35])
        - 194*(x[31]*x[46]) + 14*(x[32]*x[35]) - 12*(x[32]*x[41]) + 190*(x[33]*x[44]) - 196*(x[33]*x[46])
        - 26*(x[33]*x[49]) - 60*(x[35]*x[40]) - 82*(x[36]*x[47]) - 128*(x[37]*x[42]) + 4*(x[37]*x[44])
        + 168*(x[38]*x[42]) - 72*(x[39]*x[44]) + 142*(x[42]*x[43]) + 80*(x[42]*x[49]) - 144*(x[45]*x[47])
        + 82*(x[48]*x[49]))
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
