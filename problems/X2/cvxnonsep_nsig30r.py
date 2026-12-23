"""cvxnonsep_nsig30r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  91 variables (15 integer), 31 equations, 31 slacks
Model:        60 variables, 31 constraints (0 equalities), 90 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: log
Reference:    156.4266874, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_nsig30r.nl
Also in:      X3/cvxnonsep_nsig30r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1e-05, lb=1e-05, ub=10) for _ in range(15)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(15)]
    x += [m.Var(0) for _ in range(30)]
    m.Equation(-x[30] - 0.028*m.log(x[15]) <= 0)
    m.Equation(-x[31] - 0.041*m.log(x[16]) <= 0)
    m.Equation(-x[32] - 0.047*m.log(x[17]) <= 0)
    m.Equation(-x[33] - 0.022*m.log(x[18]) <= 0)
    m.Equation(-x[34] - 0.041*m.log(x[19]) <= 0)
    m.Equation(-x[35] - 0.026*m.log(x[20]) <= 0)
    m.Equation(-x[36] - 0.052*m.log(x[21]) <= 0)
    m.Equation(-x[37] - 0.051*m.log(x[22]) <= 0)
    m.Equation(-x[38] - 0.016*m.log(x[23]) <= 0)
    m.Equation(-x[39] - 0.038*m.log(x[24]) <= 0)
    m.Equation(-x[40] - 0.036*m.log(x[25]) <= 0)
    m.Equation(-x[41] - 0.033*m.log(x[26]) <= 0)
    m.Equation(-x[42] - 0.054*m.log(x[27]) <= 0)
    m.Equation(-x[43] - 0.016*m.log(x[28]) <= 0)
    m.Equation(-x[44] - 0.02*m.log(x[29]) <= 0)
    m.Equation(-x[45] - 0.007*m.log(x[0]) <= 0)
    m.Equation(-x[46] - 0.058*m.log(x[1]) <= 0)
    m.Equation(-x[47] - 0.04*m.log(x[2]) <= 0)
    m.Equation(-x[48] - 0.03*m.log(x[3]) <= 0)
    m.Equation(-x[49] - 0.039*m.log(x[4]) <= 0)
    m.Equation(-x[50] - 0.034*m.log(x[5]) <= 0)
    m.Equation(-x[51] - 0.04*m.log(x[6]) <= 0)
    m.Equation(-x[52] - 0.034*m.log(x[7]) <= 0)
    m.Equation(-x[53] - 0.044*m.log(x[8]) <= 0)
    m.Equation(-x[54] - 0.032*m.log(x[9]) <= 0)
    m.Equation(-x[55] - 0.061*m.log(x[10]) <= 0)
    m.Equation(-x[56] - 0.013*m.log(x[11]) <= 0)
    m.Equation(-x[57] - 0.007*m.log(x[12]) <= 0)
    m.Equation(-x[58] - 0.007*m.log(x[13]) <= 0)
    m.Equation(-x[59] - 0.004*m.log(x[14]) <= 0)
    m.Equation(x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42]
        + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[54]
        + x[55] + x[56] + x[57] + x[58] + x[59] <= -1.77195684190188)
    m.Minimize(1.69*x[0] + 0.39*x[1] + 0.45*x[2] + 0.34*x[3] + 0.46*x[4] + 1.86*x[5] + 1.46*x[6] + 0.98*x[7]
        + 1.16*x[8] + 0.47*x[9] + 0.92*x[10] + 1.43*x[11] + 1.81*x[12] + 1.78*x[13] + 0.67*x[14]
        + 1.29*x[15] + 0.76*x[16] + x[17] + 1.62*x[18] + 1.07*x[19] + 0.7*x[20] + 1.88*x[21] + 1.75*x[22]
        + 1.1*x[23] + 1.24*x[24] + 1.17*x[25] + 0.82*x[26] + 1.06*x[27] + 0.94*x[28] + 0.46*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
