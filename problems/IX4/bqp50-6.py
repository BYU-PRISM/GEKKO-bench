"""bqp50-6

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  49 variables (49 integer), 0 equations, 0 slacks
Model:        49 variables, 0 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -3693.0, optimal (Biq Mac Library)
Checked:      model equals the source; feasible, worse than the reference
Source:       bqp50-6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(49)]
    t0 = m.Intermediate(77*x[9] - 74*x[0] - 11*x[1] + 91*x[14] + 22*x[16] + 5*x[18] + 89*x[21] + 74*x[32] - 33*x[35] + 86*x[36]
        - 15*x[39] - 69*x[42] + 76*x[47] - 19*x[48] + 62*(x[0]*x[2]) - 116*(x[0]*x[7]) + 26*(x[0]*x[13])
        - 130*(x[0]*x[18]) + 122*(x[0]*x[34]) + 34*(x[0]*x[41]) + 10*(x[1]*x[4]) + 196*(x[1]*x[12])
        - 118*(x[1]*x[18]) + 58*(x[1]*x[35]) + 66*(x[1]*x[43]) - 162*(x[2]*x[38]) - 6*(x[2]*x[46])
        - 200*(x[3]*x[5]) + 8*(x[3]*x[28]) + 28*(x[4]*x[15]) - 168*(x[5]*x[11]) - 146*(x[5]*x[15])
        - 52*(x[6]*x[28]) - 24*(x[6]*x[45]) + 36*(x[6]*x[46]) - 18*(x[7]*x[30]) - 98*(x[8]*x[12])
        - 192*(x[8]*x[37]) - 16*(x[8]*x[42]) - 134*(x[8]*x[46]) + 8*(x[9]*x[12]) + 46*(x[9]*x[21])
        - 30*(x[9]*x[42]) + 8*(x[9]*x[43]) + 64*(x[10]*x[12]) - 92*(x[10]*x[15]) - 176*(x[11]*x[20])
        + 158*(x[11]*x[29]) + 128*(x[11]*x[31]) - 84*(x[12]*x[32]) + 20*(x[13]*x[15]) - 28*(x[13]*x[22])
        + 14*(x[13]*x[29]) + 98*(x[13]*x[34]) - 52*(x[14]*x[36]) + 148*(x[15]*x[17]) + 66*(x[15]*x[28])
        - 110*(x[15]*x[31]) + 72*(x[15]*x[32]) + 162*(x[15]*x[35]) - 12*(x[15]*x[40]) + 74*(x[16]*x[20])
        - 88*(x[16]*x[30]) - 50*(x[16]*x[37]) - 146*(x[18]*x[24]) + 196*(x[18]*x[29]) - 196*(x[18]*x[32])
        + 86*(x[18]*x[40]) - 98*(x[18]*x[45]) - 116*(x[19]*x[42]) - 40*(x[19]*x[43]) - 110*(x[20]*x[22])
        - 44*(x[20]*x[28]) + 34*(x[21]*x[23]) - 106*(x[21]*x[29]) - 94*(x[22]*x[29]) + 178*(x[22]*x[30])
        - 92*(x[22]*x[36]) + 182*(x[22]*x[46]) - 152*(x[23]*x[26]))
    t1 = m.Intermediate(128*(x[23]*x[32]) - 76*(x[23]*x[30]) - 188*(x[23]*x[37]) - 166*(x[24]*x[31]) + 114*(x[24]*x[32])
        + 68*(x[25]*x[37]) - 152*(x[26]*x[27]) - 82*(x[26]*x[28]) - 58*(x[26]*x[33]) + 194*(x[26]*x[42])
        + 182*(x[27]*x[35]) - 198*(x[27]*x[41]) - 174*(x[28]*x[34]) + 32*(x[28]*x[37]) + 64*(x[28]*x[46])
        - 182*(x[29]*x[30]) + 170*(x[29]*x[38]) + 38*(x[29]*x[39]) + 10*(x[29]*x[45]) - 132*(x[30]*x[33])
        - 196*(x[30]*x[43]) + 102*(x[30]*x[44]) + 4*(x[31]*x[34]) - 96*(x[31]*x[41]) - 42*(x[31]*x[42])
        + 82*(x[32]*x[33]) + 100*(x[32]*x[37]) - 136*(x[32]*x[40]) - 114*(x[32]*x[44]) - 98*(x[33]*x[36])
        - 198*(x[34]*x[46]) - 162*(x[35]*x[36]) + 146*(x[35]*x[44]) - 58*(x[38]*x[45]) + 172*(x[40]*x[42]))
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
