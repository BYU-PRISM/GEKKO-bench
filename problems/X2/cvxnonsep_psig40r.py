"""cvxnonsep_psig40r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  124 variables (20 integer), 42 equations, 42 slacks
Model:        82 variables, 42 constraints (0 equalities), 123 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: log
Reference:    86.5451047, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_psig40r.nl
Also in:      X3/cvxnonsep_psig40r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=10) for _ in range(20)]
    x.append(m.Var(1e-09, lb=1e-09))
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(20)]
    x += [m.Var(0) for _ in range(41)]
    m.Equation(-x[41] - 0.015*m.log(x[21]) <= 0)
    m.Equation(-x[42] - 0.37*m.log(x[22]) <= 0)
    m.Equation(-x[43] - 0.25*m.log(x[23]) <= 0)
    m.Equation(-x[44] - 0.24*m.log(x[24]) <= 0)
    m.Equation(-x[45] - 0.45*m.log(x[25]) <= 0)
    m.Equation(-x[46] - 0.305*m.log(x[26]) <= 0)
    m.Equation(-x[47] - 0.31*m.log(x[27]) <= 0)
    m.Equation(-x[48] - 0.43*m.log(x[28]) <= 0)
    m.Equation(-x[49] - 0.405*m.log(x[29]) <= 0)
    m.Equation(-x[50] - 0.29*m.log(x[30]) <= 0)
    m.Equation(-x[51] - 0.09*m.log(x[31]) <= 0)
    m.Equation(-x[52] - 0.12*m.log(x[32]) <= 0)
    m.Equation(-x[53] - 0.445*m.log(x[33]) <= 0)
    m.Equation(-x[54] - 0.015*m.log(x[34]) <= 0)
    m.Equation(-x[55] - 0.245*m.log(x[35]) <= 0)
    m.Equation(-x[56] - 0.085*m.log(x[36]) <= 0)
    m.Equation(-x[57] - 0.49*m.log(x[37]) <= 0)
    m.Equation(-x[58] - 0.355*m.log(x[38]) <= 0)
    m.Equation(-x[59] - 0.25*m.log(x[39]) <= 0)
    m.Equation(-x[60] - 0.235*m.log(x[40]) <= 0)
    m.Equation(-x[61] - 0.03*m.log(x[0]) <= 0)
    m.Equation(-x[62] - 0.34*m.log(x[1]) <= 0)
    m.Equation(-x[63] - 0.02*m.log(x[2]) <= 0)
    m.Equation(-x[64] - 0.035*m.log(x[3]) <= 0)
    m.Equation(-x[65] - 0.26*m.log(x[4]) <= 0)
    m.Equation(-x[66] - 0.05*m.log(x[5]) <= 0)
    m.Equation(-x[67] - 0.41*m.log(x[6]) <= 0)
    m.Equation(-x[68] - 0.41*m.log(x[7]) <= 0)
    m.Equation(-x[69] - 0.36*m.log(x[8]) <= 0)
    m.Equation(-x[70] - 0.075*m.log(x[9]) <= 0)
    m.Equation(-x[71] - 0.36*m.log(x[10]) <= 0)
    m.Equation(-x[72] - 0.33*m.log(x[11]) <= 0)
    m.Equation(-x[73] - 0.26*m.log(x[12]) <= 0)
    m.Equation(-x[74] - 0.485*m.log(x[13]) <= 0)
    m.Equation(-x[75] - 0.4*m.log(x[14]) <= 0)
    m.Equation(-x[76] - 0.225*m.log(x[15]) <= 0)
    m.Equation(-x[77] - 0.215*m.log(x[16]) <= 0)
    m.Equation(-x[78] - 0.415*m.log(x[17]) <= 0)
    m.Equation(-x[79] - 0.04*m.log(x[18]) <= 0)
    m.Equation(-x[80] - 0.065*m.log(x[19]) <= 0)
    m.Equation(-x[81] - m.log(x[20]) <= 0)
    m.Equation(x[41] + x[42] + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52] + x[53]
        + x[54] + x[55] + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] + x[62] + x[63] + x[64] + x[65]
        + x[66] + x[67] + x[68] + x[69] + x[70] + x[71] + x[72] + x[73] + x[74] + x[75] + x[76] + x[77]
        + x[78] + x[79] + x[80] + x[81] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + 40000*x[20] + x[21] + x[22] + x[23] + x[24]
        + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36]
        + x[37] + x[38] + x[39] + x[40])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
