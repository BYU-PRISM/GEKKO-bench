"""bqp50-10

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  50 variables (50 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 3 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -3507.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    t0 = m.Intermediate(98*x[7] + 48*x[32] - 87*x[49] + 12*(x[0]*x[5]) + 100*(x[0]*x[29]) + 178*(x[0]*x[42]) - 128*(x[1]*x[4])
        - 180*(x[2]*x[8]) - 60*(x[2]*x[23]) + 40*(x[2]*x[46]) - 160*(x[3]*x[10]) + 156*(x[3]*x[16])
        + 86*(x[3]*x[18]) + 70*(x[4]*x[16]) - 150*(x[4]*x[49]) - 198*(x[5]*x[10]) + 12*(x[5]*x[13])
        - 4*(x[6]*x[10]) + 18*(x[6]*x[29]) + 74*(x[6]*x[44]) - 188*(x[7]*x[29]) - 188*(x[7]*x[33])
        + 104*(x[7]*x[34]) - 122*(x[7]*x[43]) + 24*(x[8]*x[9]) + 166*(x[8]*x[17]) - 124*(x[8]*x[34])
        + 182*(x[9]*x[12]) - 54*(x[9]*x[34]) + 46*(x[9]*x[35]) + 104*(x[9]*x[37]) + 186*(x[10]*x[14])
        + 86*(x[10]*x[33]) + 118*(x[11]*x[14]) + 18*(x[11]*x[16]) - 92*(x[11]*x[18]) - 80*(x[11]*x[24])
        - 154*(x[11]*x[29]) + 60*(x[11]*x[31]) - 144*(x[11]*x[32]) - 84*(x[11]*x[37]) + 182*(x[11]*x[38])
        - 90*(x[12]*x[16]) + 60*(x[12]*x[38]) + 152*(x[12]*x[44]) - 84*(x[12]*x[46]) - 86*(x[13]*x[15])
        - 118*(x[13]*x[36]) + 18*(x[14]*x[15]) + 58*(x[14]*x[17]) + 170*(x[14]*x[19]) - 72*(x[14]*x[27])
        + 138*(x[14]*x[32]) - 24*(x[14]*x[47]) + 140*(x[15]*x[18]) + 66*(x[15]*x[39]) + 148*(x[15]*x[45])
        - 42*(x[15]*x[49]) - 130*(x[16]*x[26]) - 132*(x[16]*x[38]) - 88*(x[16]*x[40]) + 180*(x[16]*x[42])
        - 182*(x[17]*x[20]) - 130*(x[18]*x[20]) + 36*(x[18]*x[32]) - 90*(x[18]*x[36]) + 70*(x[18]*x[42])
        - 44*(x[18]*x[48]) - 158*(x[19]*x[20]) + 166*(x[19]*x[21]) - 58*(x[19]*x[23]) + 10*(x[19]*x[25])
        - 194*(x[19]*x[27]) - 78*(x[20]*x[25]) - 160*(x[20]*x[41]) - 190*(x[20]*x[42]) + 48*(x[21]*x[26])
        + 48*(x[21]*x[43]) - 144*(x[22]*x[25]) + 164*(x[22]*x[40]))
    t1 = m.Intermediate(52*(x[23]*x[24]) - 74*(x[23]*x[44]) + 22*(x[23]*x[47]) - 74*(x[24]*x[30]) + 92*(x[25]*x[48])
        - 58*(x[25]*x[49]) - 64*(x[26]*x[33]) - 102*(x[26]*x[36]) - 20*(x[26]*x[40]) - 190*(x[26]*x[47])
        - 52*(x[27]*x[49]) + 12*(x[28]*x[32]) + 160*(x[29]*x[32]) + 198*(x[30]*x[46]) + 96*(x[31]*x[32])
        - 106*(x[32]*x[33]) + 174*(x[33]*x[36]) + 118*(x[34]*x[43]) + 70*(x[34]*x[45]) - 130*(x[34]*x[46])
        + 84*(x[35]*x[45]) + 156*(x[36]*x[37]) - 38*(x[36]*x[46]) - 130*(x[36]*x[47]) - 128*(x[38]*x[41])
        - 152*(x[38]*x[43]) - 42*(x[39]*x[46]) + 10*(x[41]*x[45]) + 172*(x[42]*x[48]) + 26*(x[42]*x[49])
        - 174*(x[48]*x[49]))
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
