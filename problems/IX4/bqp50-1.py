"""bqp50-1

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  50 variables (50 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -2098.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    t0 = m.Intermediate(48*x[39] - 99*x[18] - 58*x[43] - 78*(x[0]*x[3]) + 144*(x[0]*x[42]) + 198*(x[0]*x[43])
        + 114*(x[0]*x[48]) - 156*(x[1]*x[6]) + 56*(x[1]*x[13]) - 30*(x[1]*x[31]) + 168*(x[2]*x[10])
        - 172*(x[2]*x[43]) + 154*(x[3]*x[10]) - 86*(x[3]*x[21]) + 24*(x[3]*x[26]) + 172*(x[3]*x[37])
        + 162*(x[3]*x[38]) + 96*(x[3]*x[48]) + 102*(x[4]*x[8]) + 150*(x[4]*x[15]) + 106*(x[4]*x[19])
        - 4*(x[5]*x[6]) + 136*(x[5]*x[13]) + 6*(x[5]*x[14]) + 132*(x[5]*x[15]) - 178*(x[5]*x[20])
        + 180*(x[5]*x[23]) + 152*(x[5]*x[30]) + 194*(x[6]*x[16]) + 130*(x[6]*x[17]) + 100*(x[6]*x[31])
        - 4*(x[6]*x[47]) + 44*(x[6]*x[49]) + 182*(x[7]*x[41]) + 38*(x[7]*x[48]) + 44*(x[8]*x[28])
        + 14*(x[8]*x[30]) - 44*(x[8]*x[44]) + 20*(x[8]*x[47]) + 154*(x[9]*x[19]) - 84*(x[9]*x[29])
        - 80*(x[9]*x[40]) - 70*(x[10]*x[17]) + 172*(x[10]*x[40]) + 124*(x[10]*x[41]) - 150*(x[10]*x[46])
        - 188*(x[11]*x[19]) + 190*(x[11]*x[24]) - 50*(x[11]*x[45]) - 50*(x[11]*x[46]) + 28*(x[12]*x[29])
        - 90*(x[12]*x[39]) - 96*(x[12]*x[42]) + 50*(x[12]*x[46]) + 48*(x[13]*x[18]) + 62*(x[13]*x[22])
        + 156*(x[13]*x[29]) - 118*(x[13]*x[35]) + 144*(x[14]*x[18]) - 90*(x[14]*x[20]) + 76*(x[14]*x[25])
        - 110*(x[14]*x[26]) + 106*(x[14]*x[35]) - 80*(x[15]*x[34]) + 110*(x[15]*x[36]) + 156*(x[16]*x[19])
        + 130*(x[16]*x[22]) + 32*(x[16]*x[23]) - 60*(x[16]*x[24]) + 98*(x[17]*x[32]) + 120*(x[18]*x[21])
        - 156*(x[18]*x[47]) + 56*(x[20]*x[30]) - 34*(x[20]*x[37]) + 86*(x[21]*x[24]) - 140*(x[21]*x[28])
        - 196*(x[21]*x[34]) - 162*(x[21]*x[45]) + 174*(x[21]*x[49]) - 140*(x[22]*x[26]))
    t1 = m.Intermediate(20*(x[22]*x[33]) + 86*(x[22]*x[42]) + 180*(x[22]*x[47]) + 18*(x[23]*x[32]) - 62*(x[23]*x[35])
        + 48*(x[24]*x[47]) + 100*(x[25]*x[38]) - 6*(x[26]*x[46]) - 130*(x[26]*x[48]) + 168*(x[27]*x[38])
        - 24*(x[27]*x[43]) - 124*(x[28]*x[33]) + 182*(x[28]*x[38]) - 46*(x[28]*x[49]) - 196*(x[29]*x[49])
        - 24*(x[30]*x[32]) - 28*(x[30]*x[34]) + 96*(x[31]*x[34]) + 98*(x[31]*x[47]) - 132*(x[33]*x[38])
        + 36*(x[34]*x[39]) + 176*(x[35]*x[40]) + 154*(x[36]*x[40]) - 88*(x[36]*x[49]) + 142*(x[37]*x[47])
        - 18*(x[38]*x[46]) + 72*(x[38]*x[49]) + 134*(x[39]*x[42]) + 128*(x[41]*x[44]) + 24*(x[45]*x[47])
        - 70*(x[46]*x[47]))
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
