"""cvxnonsep_pcon40r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  119 variables (20 integer), 40 equations, 40 slacks
Model:        79 variables, 40 constraints (0 equalities), 118 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    -46.59916883, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_pcon40r.nl
Also in:      X3/cvxnonsep_pcon40r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(20)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(20)]
    x += [m.Var(0) for _ in range(39)]
    m.Equation(2**(x[20] + x[21]) - x[40] <= 0)
    m.Equation(2**(x[21] + x[22]) - x[41] <= 0)
    m.Equation(2**(x[22] + x[23]) - x[42] <= 0)
    m.Equation(2**(x[23] + x[24]) - x[43] <= 0)
    m.Equation(2**(x[24] + x[25]) - x[44] <= 0)
    m.Equation(2**(x[25] + x[26]) - x[45] <= 0)
    m.Equation(2**(x[26] + x[27]) - x[46] <= 0)
    m.Equation(2**(x[27] + x[28]) - x[47] <= 0)
    m.Equation(2**(x[28] + x[29]) - x[48] <= 0)
    m.Equation(2**(x[29] + x[30]) - x[49] <= 0)
    m.Equation(2**(x[30] + x[31]) - x[50] <= 0)
    m.Equation(2**(x[31] + x[32]) - x[51] <= 0)
    m.Equation(2**(x[32] + x[33]) - x[52] <= 0)
    m.Equation(2**(x[33] + x[34]) - x[53] <= 0)
    m.Equation(2**(x[34] + x[35]) - x[54] <= 0)
    m.Equation(2**(x[35] + x[36]) - x[55] <= 0)
    m.Equation(2**(x[36] + x[37]) - x[56] <= 0)
    m.Equation(2**(x[37] + x[38]) - x[57] <= 0)
    m.Equation(2**(x[38] + x[39]) - x[58] <= 0)
    m.Equation(2**(x[39] + x[0]) - x[59] <= 0)
    m.Equation(2**(x[0] + x[1]) - x[60] <= 0)
    m.Equation(2**(x[1] + x[2]) - x[61] <= 0)
    m.Equation(2**(x[2] + x[3]) - x[62] <= 0)
    m.Equation(2**(x[3] + x[4]) - x[63] <= 0)
    m.Equation(2**(x[4] + x[5]) - x[64] <= 0)
    m.Equation(2**(x[5] + x[6]) - x[65] <= 0)
    m.Equation(2**(x[6] + x[7]) - x[66] <= 0)
    m.Equation(2**(x[7] + x[8]) - x[67] <= 0)
    m.Equation(2**(x[8] + x[9]) - x[68] <= 0)
    m.Equation(2**(x[9] + x[10]) - x[69] <= 0)
    m.Equation(2**(x[10] + x[11]) - x[70] <= 0)
    m.Equation(2**(x[11] + x[12]) - x[71] <= 0)
    m.Equation(2**(x[12] + x[13]) - x[72] <= 0)
    m.Equation(2**(x[13] + x[14]) - x[73] <= 0)
    m.Equation(2**(x[14] + x[15]) - x[74] <= 0)
    m.Equation(2**(x[15] + x[16]) - x[75] <= 0)
    m.Equation(2**(x[16] + x[17]) - x[76] <= 0)
    m.Equation(2**(x[17] + x[18]) - x[77] <= 0)
    m.Equation(2**(x[18] + x[19]) - x[78] <= 0)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52]
        + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64]
        + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76]
        + x[77] + x[78] <= 480)
    m.Minimize(-(0.65*x[0]) - 0.68*x[1] - 0.64*x[2] - 0.95*x[3] - 0.21*x[4] - 0.71*x[5] - 0.24*x[6] - 0.12*x[7]
        - 0.61*x[8] - 0.45*x[9] - 0.46*x[10] - 0.66*x[11] - 0.77*x[12] - 0.35*x[13] - 0.66*x[14]
        - 0.42*x[15] - 0.84*x[16] - 0.83*x[17] - 0.26*x[18] - 0.61*x[19] - 0.18*x[20] - 0.72*x[21]
        - 0.47*x[22] - 0.15*x[23] - 0.34*x[24] - 0.61*x[25] - 0.19*x[26] - 0.74*x[27] - 0.24*x[28]
        - 0.92*x[29] - 0.27*x[30] - 0.77*x[31] - 0.19*x[32] - 0.29*x[33] - 0.09*x[34] - 0.58*x[35]
        - 0.68*x[36] - 0.55*x[37] - 0.43*x[38] - 0.64*x[39])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
