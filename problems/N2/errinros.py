"""errinros

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear function similar to the chained Rosenbrock problem CHNROSNB
Type:         NLP, minimize
Solver size:  50 variables (0 integer), 0 equations, 0 slacks
Model:        50 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    39.9041549738, best known (Gekko with APOPT, feasible in the source model)
Checked:      model equals the source; feasible, better than the previous reference
Source:       errinros.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(-1) for _ in range(50)]
    t0 = m.Intermediate((x[0] - 31.359999999999996*x[1]**2)**2 + (x[1] - 92.16*x[2]**2)**2
        + (x[2] - 31.359999999999996*x[3]**2)**2 + (x[3] - 49*x[4]**2)**2 + (x[4] - 23.04*x[5]**2)**2
        + (x[5] - 81*x[6]**2)**2 + (x[6] - 23.04*x[7]**2)**2 + (x[7] - 16*x[8]**2)**2
        + (x[8] - 19.360000000000003*x[9]**2)**2 + (x[9] - 36*x[10]**2)**2
        + (x[10] - 40.96000000000001*x[11]**2)**2 + (x[11] - 25*x[12]**2)**2 + (x[12] - 25*x[13]**2)**2
        + (x[13] - 23.04*x[14]**2)**2 + (x[14] - 23.04*x[15]**2)**2
        + (x[15] - 31.359999999999996*x[16]**2)**2 + (x[16] - 4*x[17]**2)**2 + (x[17] - 4*x[18]**2)**2
        + (x[18] - 25*x[19]**2)**2 + (x[19] - 51.84*x[20]**2)**2 + (x[20] - 9*x[21]**2)**2
        + (x[21] - 25*x[22]**2)**2 + (x[22] - 31.359999999999996*x[23]**2)**2
        + (x[23] - 40.96000000000001*x[24]**2)**2 + (x[24] - 64*x[25]**2)**2 + (x[25] - 16*x[26]**2)**2
        + (x[26] - 40.96000000000001*x[27]**2)**2 + (x[27] - 25*x[28]**2)**2 + (x[28] - 121*x[29]**2)**2
        + (x[29] - 25*x[30]**2)**2 + (x[30] - 25*x[31]**2)**2 + (x[31] - 25*x[32]**2)**2
        + (x[32] - 144*x[33]**2)**2 + (x[33] - 36*x[34]**2)**2 + (x[34] - 64*x[35]**2)**2
        + (x[35] - 25*x[36]**2)**2 + (x[36] - 31.359999999999996*x[37]**2)**2
        + (x[37] - 51.84*x[38]**2)**2 + (x[38] - 36*x[39]**2)**2 + (x[39] - 77.44000000000001*x[40]**2)**2
        + (x[40] - 31.359999999999996*x[41]**2)**2 + (x[41] - 36*x[42]**2)**2 + (x[42] - 25*x[43]**2)**2
        + (x[43] - 64*x[44]**2)**2 + (x[44] - 36*x[45]**2)**2 + (x[45] - 25*x[46]**2)**2
        + (x[46] - 31.359999999999996*x[47]**2)**2 + (x[47] - 5.76*x[48]**2)**2 + (x[48] - 36*x[49]**2)**2
        + (x[1] - 1)**2 + (x[2] - 1)**2 + (x[3] - 1)**2 + (x[4] - 1)**2 + (x[5] - 1)**2 + (x[6] - 1)**2
        + (x[7] - 1)**2 + (x[8] - 1)**2 + (x[9] - 1)**2 + (x[10] - 1)**2 + (x[11] - 1)**2 + (x[12] - 1)**2
        + (x[13] - 1)**2 + (x[14] - 1)**2 + (x[15] - 1)**2 + (x[16] - 1)**2 + (x[17] - 1)**2
        + (x[18] - 1)**2 + (x[19] - 1)**2 + (x[20] - 1)**2 + (x[21] - 1)**2 + (x[22] - 1)**2
        + (x[23] - 1)**2 + (x[24] - 1)**2 + (x[25] - 1)**2 + (x[26] - 1)**2 + (x[27] - 1)**2
        + (x[28] - 1)**2 + (x[29] - 1)**2 + (x[30] - 1)**2 + (x[31] - 1)**2)
    t1 = m.Intermediate((x[32] - 1)**2 + (x[33] - 1)**2 + (x[34] - 1)**2 + (x[35] - 1)**2 + (x[36] - 1)**2 + (x[37] - 1)**2
        + (x[38] - 1)**2 + (x[39] - 1)**2 + (x[40] - 1)**2 + (x[41] - 1)**2 + (x[42] - 1)**2
        + (x[43] - 1)**2 + (x[44] - 1)**2 + (x[45] - 1)**2 + (x[46] - 1)**2 + (x[47] - 1)**2
        + (x[48] - 1)**2 + (x[49] - 1)**2)
    m.Minimize(t0 + t1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
