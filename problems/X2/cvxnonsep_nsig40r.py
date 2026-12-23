"""cvxnonsep_nsig40r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  121 variables (20 integer), 41 equations, 41 slacks
Model:        80 variables, 41 constraints (0 equalities), 120 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: log powers
Reference:    133.9613305, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_nsig40r.nl
Also in:      X3/cvxnonsep_nsig40r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1e-05, lb=1e-05, ub=10) for _ in range(20)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(20)]
    x += [m.Var(0) for _ in range(40)]
    m.Equation(-x[40] - 0.035*m.log(x[20]) <= 0)
    m.Equation(-x[41] - 0.003*m.log(x[21]) <= 0)
    m.Equation(-x[42] - 0.04*m.log(x[22]) <= 0)
    m.Equation(-x[43] - 0.044*m.log(x[23]) <= 0)
    m.Equation(-x[44] - 0.046*m.log(x[24]) <= 0)
    m.Equation(-x[45] - 0.04*m.log(x[25]) <= 0)
    m.Equation(-x[46] - 0.037*m.log(x[26]) <= 0)
    m.Equation(-x[47] - 0.024*m.log(x[27]) <= 0)
    m.Equation(-x[48] - 0.008*m.log(x[28]) <= 0)
    m.Equation(-x[49] - 0.019*m.log(x[29]) <= 0)
    m.Equation(-x[50] - 0.006*m.log(x[30]) <= 0)
    m.Equation(-x[51] - 0.001*m.log(x[31]) <= 0)
    m.Equation(-x[52] - 0.044*m.log(x[32]) <= 0)
    m.Equation(-x[53] - 0.014*m.log(x[33]) <= 0)
    m.Equation(-x[54] - 0.014*m.log(x[34]) <= 0)
    m.Equation(-x[55] - 0.016*m.log(x[35]) <= 0)
    m.Equation(-x[56] - 0.022*m.log(x[36]) <= 0)
    m.Equation(-x[57] - 0.03*m.log(x[37]) <= 0)
    m.Equation(-x[58] - 0.001*m.log(x[38]) <= 0)
    m.Equation(-x[59] - 0.039*m.log(x[39]) <= 0)
    m.Equation(-x[60] - 0.026*m.log(x[0]) <= 0)
    m.Equation(-x[61] - 0.04*m.log(x[1]) <= 0)
    m.Equation(-x[62] - 0.016*m.log(x[2]) <= 0)
    m.Equation(-x[63] - m.log(x[3]**0.021) <= 0)
    m.Equation(-x[64] - m.log(x[4]**0.003) <= 0)
    m.Equation(-x[65] - 0.008*m.log(x[5]) <= 0)
    m.Equation(-x[66] - 0.031*m.log(x[6]) <= 0)
    m.Equation(-x[67] - 0.015*m.log(x[7]) <= 0)
    m.Equation(-x[68] - 0.042*m.log(x[8]) <= 0)
    m.Equation(-x[69] - 0.006*m.log(x[9]) <= 0)
    m.Equation(-x[70] - 0.046*m.log(x[10]) <= 0)
    m.Equation(-x[71] - 0.025*m.log(x[11]) <= 0)
    m.Equation(-x[72] - 0.033*m.log(x[12]) <= 0)
    m.Equation(-x[73] - 0.047*m.log(x[13]) <= 0)
    m.Equation(-x[74] - 0.013*m.log(x[14]) <= 0)
    m.Equation(-x[75] - 0.019*m.log(x[15]) <= 0)
    m.Equation(-x[76] - 0.022*m.log(x[16]) <= 0)
    m.Equation(-x[77] - 0.036*m.log(x[17]) <= 0)
    m.Equation(-x[78] - 0.038*m.log(x[18]) <= 0)
    m.Equation(-x[79] - 0.005*m.log(x[19]) <= 0)
    m.Equation(x[40] + x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52]
        + x[53] + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64]
        + x[65] + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76]
        + x[77] + x[78] + x[79] <= -1.6094379124341)
    m.Minimize(0.25*x[0] + 0.98*x[1] + 1.71*x[2] + 1.75*x[3] + 0.54*x[4] + 0.42*x[5] + 1.13*x[6] + 1.28*x[7]
        + 0.83*x[8] + 0.41*x[9] + 1.9*x[10] + 0.16*x[11] + 0.21*x[12] + 0.28*x[13] + 0.33*x[14]
        + 1.24*x[15] + 1.15*x[16] + 0.1*x[17] + 1.86*x[18] + 1.46*x[19] + 1.1*x[20] + 1.86*x[21]
        + 0.86*x[22] + 1.23*x[23] + 0.72*x[24] + 0.47*x[25] + 0.98*x[26] + 0.39*x[27] + 0.25*x[28]
        + 0.41*x[29] + 0.29*x[30] + 0.38*x[31] + 1.49*x[32] + 1.27*x[33] + 0.56*x[34] + 1.08*x[35]
        + 1.39*x[36] + x[37] + 1.37*x[38] + 0.89*x[39])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
