"""markshare_4_0

Set:          M2, MIPLIB 2017 benchmark set
Application:  market sharing, very hard for its size
Type:         MILP, minimize
Solver size:  34 variables (30 integer), 4 equations, 0 slacks
Model:        34 variables, 4 constraints (4 equalities), 127 linear or quadratic nonzeros
Features:     mixed binary; equality constraints only
Reference:    1.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; same answer
Source:       markshare_4_0.mps.gz
Also in:      L4/markshare_4_0, M3/markshare_4_0
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(30)]
    m.Equation(x[0] + 17*x[4] + 75*x[5] + 9*x[6] + 87*x[7] + 58*x[8] + 79*x[9] + 69*x[10] + 37*x[11] + 88*x[12]
        + 75*x[13] + 45*x[14] + 35*x[15] + 73*x[16] + 26*x[17] + 39*x[18] + 78*x[19] + 85*x[20] + 58*x[21]
        + 72*x[22] + 8*x[23] + 46*x[24] + 11*x[25] + 55*x[26] + 39*x[27] + 57*x[28] + 96*x[29] + 87*x[30]
        + 16*x[31] + 27*x[32] + 26*x[33] == 786)
    m.Equation(x[1] + 93*x[4] + 44*x[5] + 79*x[6] + 12*x[7] + 8*x[8] + 95*x[9] + 2*x[10] + 15*x[11] + 38*x[12]
        + 15*x[13] + 53*x[14] + 88*x[15] + 43*x[16] + 26*x[17] + 31*x[18] + 77*x[19] + 10*x[20] + 77*x[21]
        + 71*x[22] + 22*x[23] + 76*x[24] + 41*x[25] + 65*x[26] + 93*x[27] + 50*x[28] + 69*x[29] + 44*x[30]
        + 61*x[31] + 58*x[32] + 63*x[33] == 759)
    m.Equation(x[2] + 46*x[4] + 63*x[5] + 13*x[6] + 97*x[7] + 14*x[8] + 45*x[9] + 32*x[10] + 96*x[11] + 36*x[12]
        + 40*x[13] + 10*x[14] + 96*x[15] + 99*x[16] + 58*x[17] + 87*x[18] + 15*x[19] + 91*x[20] + 65*x[21]
        + 6*x[22] + 96*x[23] + 97*x[24] + 79*x[25] + 81*x[26] + 57*x[27] + 28*x[28] + 97*x[29] + 58*x[30]
        + 44*x[31] + 37*x[32] + 93*x[33] == 888)
    m.Equation(x[3] + 2*x[4] + 77*x[5] + 73*x[6] + 59*x[7] + 43*x[8] + 64*x[9] + 75*x[10] + 6*x[11] + 5*x[12]
        + 78*x[13] + 71*x[14] + 12*x[15] + 30*x[16] + 7*x[17] + 69*x[18] + 36*x[19] + 73*x[20] + 19*x[21]
        + 15*x[22] + 16*x[23] + 84*x[24] + 55*x[25] + 32*x[26] + 53*x[27] + 43*x[28] + 21*x[29] + 73*x[30]
        + 59*x[32] + 48*x[33] == 649)
    m.Minimize(x[0] + x[1] + x[2] + x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
