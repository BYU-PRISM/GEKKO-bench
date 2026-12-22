"""gka1a

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  50 variables (50 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 50 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -3414.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       gka1a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    t0 = m.Intermediate(31*x[1] - 100*x[0] + 34*x[2] - 87*x[3] + 47*x[4] - 36*x[5] + 45*x[6] + 64*x[7] + 30*x[8] - 9*x[9]
        + 51*x[10] + 46*x[11] + 91*x[12] - 35*x[13] + 92*x[14] - 45*x[15] - 42*x[16] - 54*x[17] - 37*x[18]
        + 98*x[19] - 96*x[20] - 52*x[21] - 23*x[22] + 49*x[23] - 91*x[24] + 94*x[25] + 94*x[26] + 68*x[27]
        - 49*x[28] + 22*x[29] - 2*x[30] + 52*x[31] - 30*x[32] - 92*x[33] + 26*x[34] + 99*x[35] + 91*x[36]
        + 49*x[37] + 83*x[38] - 79*x[39] + 93*x[40] - 65*x[41] - 41*x[42] - 92*x[43] - 44*x[44] - 56*x[45]
        + 4*x[46] - 23*x[47] + 7*x[48] - x[49] + 52*(x[0]*x[1]) - 156*(x[0]*x[18]) - 132*(x[0]*x[29])
        - 48*(x[1]*x[11]) + 178*(x[1]*x[13]) + 32*(x[1]*x[14]) + 34*(x[1]*x[23]) + 78*(x[1]*x[43])
        - 44*(x[2]*x[12]) + 48*(x[2]*x[27]) + 76*(x[2]*x[30]) + 38*(x[3]*x[5]) - 30*(x[3]*x[19])
        - 140*(x[3]*x[23]) + 68*(x[3]*x[25]) - 66*(x[3]*x[41]) - 60*(x[3]*x[46]) + 112*(x[4]*x[6])
        + 44*(x[4]*x[7]) + 170*(x[4]*x[16]) + 16*(x[4]*x[23]) + 136*(x[4]*x[30]) - 170*(x[4]*x[31])
        - 192*(x[5]*x[14]) - 118*(x[5]*x[21]) - 102*(x[5]*x[22]) - 100*(x[5]*x[28]) + 180*(x[5]*x[30])
        + 26*(x[6]*x[16]) + 62*(x[6]*x[23]))
    t1 = m.Intermediate(178*(x[7]*x[38]) - 150*(x[6]*x[42]) - 78*(x[7]*x[37]) - 18*(x[8]*x[20]) - 174*(x[8]*x[21])
        - 188*(x[8]*x[29]) - 18*(x[8]*x[33]) + 54*(x[8]*x[37]) + 78*(x[8]*x[47]) + 92*(x[9]*x[15])
        - 68*(x[9]*x[16]) + 22*(x[9]*x[39]) - 126*(x[10]*x[34]) - 68*(x[10]*x[37]) - 126*(x[12]*x[21])
        - 116*(x[12]*x[31]) - 164*(x[12]*x[44]) - 164*(x[12]*x[48]) - 48*(x[13]*x[19]) + 94*(x[13]*x[21])
        + 152*(x[13]*x[33]) - 72*(x[13]*x[43]) + 126*(x[13]*x[47]) - 10*(x[14]*x[18]) - 196*(x[14]*x[27])
        + 74*(x[14]*x[30]) + 16*(x[14]*x[35]) + 38*(x[15]*x[19]) + 128*(x[16]*x[36]) - 200*(x[16]*x[39])
        - 38*(x[17]*x[27]) + 22*(x[17]*x[35]) + 2*(x[17]*x[46]) + 108*(x[18]*x[22]) - 54*(x[18]*x[24])
        + 36*(x[18]*x[39]) + 90*(x[18]*x[45]) + 4*(x[18]*x[48]) + 110*(x[19]*x[21]) + 66*(x[19]*x[32])
        - 150*(x[19]*x[38]) - 94*(x[20]*x[21]) + 130*(x[20]*x[26]) + 168*(x[20]*x[30]) + 132*(x[21]*x[46])
        - 78*(x[22]*x[26]) + 98*(x[22]*x[37]) - 56*(x[22]*x[42]) + 26*(x[23]*x[30]) - 172*(x[23]*x[36])
        - 26*(x[23]*x[41]) + 64*(x[24]*x[33]) + 76*(x[24]*x[34]) - 158*(x[25]*x[40]) - 164*(x[26]*x[31])
        + 126*(x[26]*x[38]) - 122*(x[27]*x[42]) - 82*(x[28]*x[30]) + 128*(x[29]*x[38]) - 176*(x[30]*x[31])
        - 86*(x[30]*x[40]) + 16*(x[30]*x[42]) - 122*(x[30]*x[45]) + 120*(x[31]*x[38]) + 48*(x[31]*x[41])
        + 96*(x[32]*x[38]) - 198*(x[33]*x[47]) + 86*(x[34]*x[41]) + 102*(x[34]*x[47]) + 122*(x[38]*x[47])
        - 152*(x[39]*x[44]) + 66*(x[40]*x[48]) + 136*(x[41]*x[47]) + 108*(x[43]*x[46]) + 200*(x[46]*x[47])
        + 34*(x[47]*x[48]))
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
