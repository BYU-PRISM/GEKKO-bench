"""cvxnonsep_normcon40r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  121 variables (20 integer), 41 equations, 41 slacks
Model:        80 variables, 41 constraints (0 equalities), 120 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; quadratic constraints
Reference:    -32.62966972, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_normcon40r.nl
Also in:      X3/cvxnonsep_normcon40r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(20)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(20)]
    x += [m.Var(0, lb=0) for _ in range(40)]
    m.Equation(x[20]**2 - x[40] <= 0)
    m.Equation(x[21]**2 - x[41] <= 0)
    m.Equation(x[22]**2 - x[42] <= 0)
    m.Equation(x[23]**2 - x[43] <= 0)
    m.Equation(x[24]**2 - x[44] <= 0)
    m.Equation(x[25]**2 - x[45] <= 0)
    m.Equation(x[26]**2 - x[46] <= 0)
    m.Equation(x[27]**2 - x[47] <= 0)
    m.Equation(x[28]**2 - x[48] <= 0)
    m.Equation(x[29]**2 - x[49] <= 0)
    m.Equation(x[30]**2 - x[50] <= 0)
    m.Equation(x[31]**2 - x[51] <= 0)
    m.Equation(x[32]**2 - x[52] <= 0)
    m.Equation(x[33]**2 - x[53] <= 0)
    m.Equation(x[34]**2 - x[54] <= 0)
    m.Equation(x[35]**2 - x[55] <= 0)
    m.Equation(x[36]**2 - x[56] <= 0)
    m.Equation(x[37]**2 - x[57] <= 0)
    m.Equation(x[38]**2 - x[58] <= 0)
    m.Equation(x[39]**2 - x[59] <= 0)
    m.Equation(x[0]**2 - x[60] <= 0)
    m.Equation(x[1]**2 - x[61] <= 0)
    m.Equation(x[2]**2 - x[62] <= 0)
    m.Equation(x[3]**2 - x[63] <= 0)
    m.Equation(x[4]**2 - x[64] <= 0)
    m.Equation(x[5]**2 - x[65] <= 0)
    m.Equation(x[6]**2 - x[66] <= 0)
    m.Equation(x[7]**2 - x[67] <= 0)
    m.Equation(x[8]**2 - x[68] <= 0)
    m.Equation(x[9]**2 - x[69] <= 0)
    m.Equation(x[10]**2 - x[70] <= 0)
    m.Equation(x[11]**2 - x[71] <= 0)
    m.Equation(x[12]**2 - x[72] <= 0)
    m.Equation(x[13]**2 - x[73] <= 0)
    m.Equation(x[14]**2 - x[74] <= 0)
    m.Equation(x[15]**2 - x[75] <= 0)
    m.Equation(x[16]**2 - x[76] <= 0)
    m.Equation(x[17]**2 - x[77] <= 0)
    m.Equation(x[18]**2 - x[78] <= 0)
    m.Equation(x[19]**2 - x[79] <= 0)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52]
        + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64]
        + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76]
        + x[77] + x[78] + x[79] <= 99.9999)
    m.Minimize(-(0.91*x[0]) - 0.88*x[1] - 0.82*x[2] - 0.26*x[3] - 0.02*x[4] - 0.43*x[5] - 0.31*x[6] - 0.59*x[7]
        - 0.16*x[8] - 0.18*x[9] - 0.42*x[10] - 0.09*x[11] - 0.6*x[12] - 0.47*x[13] - 0.7*x[14] - 0.7*x[15]
        - 0.64*x[16] - 0.03*x[17] - 0.07*x[18] - 0.32*x[19] - 0.64*x[20] - 0.38*x[21] - 0.19*x[22]
        - 0.43*x[23] - 0.48*x[24] - 0.12*x[25] - 0.59*x[26] - 0.23*x[27] - 0.38*x[28] - 0.85*x[29]
        - 0.25*x[30] - 0.29*x[31] - 0.62*x[32] - 0.82*x[33] - 0.27*x[34] - 0.98*x[35] - 0.73*x[36]
        - 0.34*x[37] - 0.58*x[38] - 0.11*x[39])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
