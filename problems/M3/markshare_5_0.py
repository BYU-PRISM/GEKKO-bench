"""markshare_5_0

Set:          M3, MIPLIB 2017 collection, easy part
Application:  market sharing, very hard for its size
Type:         MILP, minimize
Solver size:  45 variables (40 integer), 5 equations, 0 slacks
Model:        45 variables, 5 constraints (5 equalities), 208 linear or quadratic nonzeros
Features:     mixed binary; equality constraints only
Reference:    1.0, optimal (MIPLIB 2017 .solu file)
Checked:      model equals the source; not solved in the time limit
Source:       markshare_5_0.mps.gz
Also in:      M4/markshare_5_0
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(40)]
    m.Equation(x[0] + 17*x[5] + 75*x[6] + 9*x[7] + 87*x[8] + 58*x[9] + 79*x[10] + 69*x[11] + 37*x[12] + 88*x[13]
        + 75*x[14] + 45*x[15] + 35*x[16] + 73*x[17] + 26*x[18] + 39*x[19] + 78*x[20] + 85*x[21] + 58*x[22]
        + 72*x[23] + 8*x[24] + 46*x[25] + 11*x[26] + 55*x[27] + 39*x[28] + 57*x[29] + 96*x[30] + 87*x[31]
        + 16*x[32] + 27*x[33] + 26*x[34] + 93*x[35] + 44*x[36] + 79*x[37] + 12*x[38] + 8*x[39] + 95*x[40]
        + 2*x[41] + 15*x[42] + 38*x[43] + 15*x[44] == 987)
    m.Equation(x[1] + 53*x[5] + 88*x[6] + 43*x[7] + 26*x[8] + 31*x[9] + 77*x[10] + 10*x[11] + 77*x[12] + 71*x[13]
        + 22*x[14] + 76*x[15] + 41*x[16] + 65*x[17] + 93*x[18] + 50*x[19] + 69*x[20] + 44*x[21] + 61*x[22]
        + 58*x[23] + 63*x[24] + 46*x[25] + 63*x[26] + 13*x[27] + 97*x[28] + 14*x[29] + 45*x[30] + 32*x[31]
        + 96*x[32] + 36*x[33] + 40*x[34] + 10*x[35] + 96*x[36] + 99*x[37] + 58*x[38] + 87*x[39] + 15*x[40]
        + 91*x[41] + 65*x[42] + 6*x[43] + 96*x[44] == 1111)
    m.Equation(x[2] + 97*x[5] + 79*x[6] + 81*x[7] + 57*x[8] + 28*x[9] + 97*x[10] + 58*x[11] + 44*x[12] + 37*x[13]
        + 93*x[14] + 2*x[15] + 77*x[16] + 73*x[17] + 59*x[18] + 43*x[19] + 64*x[20] + 75*x[21] + 6*x[22]
        + 5*x[23] + 78*x[24] + 71*x[25] + 12*x[26] + 30*x[27] + 7*x[28] + 69*x[29] + 36*x[30] + 73*x[31]
        + 19*x[32] + 15*x[33] + 16*x[34] + 84*x[35] + 55*x[36] + 32*x[37] + 53*x[38] + 43*x[39] + 21*x[40]
        + 73*x[41] + 59*x[43] + 48*x[44] == 984)
    m.Equation(x[3] + 94*x[5] + 76*x[6] + 12*x[7] + x[8] + 50*x[9] + 85*x[10] + 86*x[11] + 9*x[12] + 86*x[13]
        + 79*x[14] + 58*x[15] + 10*x[16] + 83*x[17] + 75*x[18] + 91*x[19] + 51*x[20] + 89*x[21] + 97*x[22]
        + 57*x[23] + 47*x[24] + 42*x[25] + 65*x[26] + 88*x[27] + 59*x[28] + 22*x[29] + 100*x[30]
        + 16*x[31] + 70*x[32] + 70*x[33] + 99*x[34] + 65*x[35] + 66*x[36] + 85*x[37] + 68*x[38] + 97*x[39]
        + 33*x[40] + 80*x[41] + 16*x[42] + 87*x[43] + 60*x[44] == 1262)
    m.Equation(x[4] + 42*x[5] + 99*x[6] + 87*x[7] + 46*x[8] + 24*x[9] + 85*x[10] + 85*x[11] + 74*x[12] + 13*x[13]
        + 48*x[14] + 79*x[15] + 50*x[16] + 57*x[17] + 44*x[18] + 3*x[19] + 33*x[20] + 43*x[21] + 58*x[22]
        + 8*x[23] + 68*x[24] + 59*x[25] + 23*x[26] + 75*x[27] + 96*x[28] + 87*x[29] + 7*x[30] + 54*x[31]
        + 38*x[32] + 72*x[34] + 5*x[35] + 2*x[36] + 76*x[37] + 63*x[38] + 94*x[39] + 55*x[40] + 41*x[41]
        + 39*x[42] + 19*x[43] + 31*x[44] == 991)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
