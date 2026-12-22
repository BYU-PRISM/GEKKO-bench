"""bqp50-9

Set:          IX4, Biq Mac Library, binary quadratic and max-cut
Application:  unconstrained binary quadratic program
Type:         MIQP, minimize
Solver size:  50 variables (50 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 7 linear or quadratic nonzeros
Features:     nonconvex; pure binary; bounds only
Reference:    -3780.0, optimal (Biq Mac Library)
Checked:      model equals the source; same answer
Source:       bqp50-9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(50)]
    t0 = m.Intermediate(89*x[4] + 70*x[12] - 84*x[21] + 28*x[24] + 87*x[29] - 9*x[43] - 69*x[44] + 146*(x[0]*x[8])
        - 44*(x[0]*x[9]) + 180*(x[0]*x[21]) + 34*(x[0]*x[31]) - 42*(x[1]*x[2]) - 168*(x[1]*x[34])
        + 132*(x[1]*x[43]) - 132*(x[2]*x[3]) + 18*(x[2]*x[10]) - 174*(x[2]*x[19]) - 18*(x[2]*x[28])
        + 120*(x[2]*x[29]) + 168*(x[2]*x[31]) - 162*(x[2]*x[32]) + 30*(x[2]*x[36]) + 32*(x[3]*x[25])
        + 198*(x[3]*x[48]) + 24*(x[4]*x[41]) + 122*(x[5]*x[34]) - 200*(x[6]*x[16]) - 52*(x[6]*x[19])
        - 120*(x[6]*x[27]) + 48*(x[7]*x[9]) - 96*(x[7]*x[15]) + 34*(x[7]*x[22]) - 188*(x[7]*x[24])
        - 196*(x[7]*x[31]) - 28*(x[7]*x[35]) - 146*(x[7]*x[45]) - 122*(x[8]*x[35]) + 140*(x[8]*x[37])
        + 34*(x[8]*x[47]) + 14*(x[9]*x[29]) - 56*(x[9]*x[39]) + 126*(x[9]*x[41]) - 42*(x[9]*x[44])
        - 80*(x[10]*x[29]) - 98*(x[10]*x[30]) - 110*(x[10]*x[33]) + 64*(x[10]*x[41]) - 66*(x[10]*x[48])
        - 190*(x[11]*x[13]) - 56*(x[11]*x[46]) + 18*(x[12]*x[17]) - 160*(x[12]*x[23]) + 100*(x[12]*x[35])
        - 192*(x[12]*x[44]) + 68*(x[12]*x[45]) - 24*(x[12]*x[47]) + 6*(x[13]*x[17]) - 142*(x[14]*x[22])
        + 72*(x[14]*x[23]) + 94*(x[14]*x[43]) + 190*(x[15]*x[24]) + 32*(x[15]*x[26]) - 34*(x[15]*x[31])
        - 80*(x[15]*x[35]) - 6*(x[15]*x[48]) - 122*(x[16]*x[35]) + 48*(x[17]*x[24]) - 62*(x[18]*x[19])
        + 140*(x[18]*x[23]) + 24*(x[18]*x[29]) + 154*(x[18]*x[33]) - 72*(x[19]*x[25]) - 198*(x[19]*x[41])
        + 110*(x[19]*x[45]) + 180*(x[19]*x[46]) + 48*(x[20]*x[21]) + 82*(x[20]*x[23]) - 62*(x[20]*x[47])
        - 126*(x[20]*x[49]) + 178*(x[21]*x[24]))
    t1 = m.Intermediate(20*(x[21]*x[37]) - 104*(x[21]*x[38]) - 162*(x[22]*x[23]) + 166*(x[22]*x[30]) + 166*(x[22]*x[37])
        + 150*(x[23]*x[43]) + 52*(x[23]*x[45]) + 42*(x[24]*x[29]) + 164*(x[24]*x[41]) - 8*(x[25]*x[36])
        + 10*(x[25]*x[47]) - 166*(x[25]*x[48]) - 138*(x[26]*x[29]) - 124*(x[26]*x[32]) - 190*(x[26]*x[40])
        + 144*(x[26]*x[41]) - 138*(x[26]*x[45]) - 86*(x[27]*x[30]) - 122*(x[27]*x[32]) + 46*(x[27]*x[33])
        + 170*(x[27]*x[46]) + 34*(x[28]*x[31]) - 190*(x[28]*x[40]) - 160*(x[29]*x[31]) + 58*(x[29]*x[37])
        + 60*(x[29]*x[40]) - 184*(x[30]*x[37]) - 88*(x[31]*x[32]) - 44*(x[31]*x[34]) - 168*(x[31]*x[42])
        - 48*(x[31]*x[45]) - 106*(x[32]*x[36]) + 12*(x[32]*x[40]) + 2*(x[33]*x[34]) - 6*(x[34]*x[39])
        + 6*(x[34]*x[44]) + 16*(x[35]*x[38]) + 138*(x[37]*x[40]) - 124*(x[37]*x[49]) + 148*(x[38]*x[40])
        + 192*(x[38]*x[44]) + 28*(x[39]*x[41]) + 4*(x[39]*x[47]) - 116*(x[41]*x[43]) + 172*(x[41]*x[44])
        + 68*(x[42]*x[44]) + 64*(x[42]*x[47]) + 186*(x[46]*x[48]) - 156*(x[47]*x[48]))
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
