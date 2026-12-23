"""cvxnonsep_nsig40

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  41 variables (20 integer), 1 equation, 1 slack
Model:        40 variables, 1 constraint (0 equalities), 40 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    133.9613305, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_nsig40.nl
Also in:      X3/cvxnonsep_nsig40
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1e-05, lb=1e-05, ub=10) for _ in range(20)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(20)]
    m.Equation(-(0.2*(x[20]**0.035*x[21]**0.003*x[22]**0.04*x[23]**0.044*x[24]**0.046*x[25]**0.04*x[26]**0.037*x[27]**0.024*x[28]**0.008*x[29]**0.019*x[30]**0.006*x[31]**0.001*x[32]**0.044*x[33]**0.014*x[34]**0.014*x[35]**0.016*x[36]**0.022*x[37]**0.03*x[38]**0.001*x[39]**0.039*x[0]**0.026*x[1]**0.04*x[2]**0.016*x[3]**0.021*x[4]**0.003*x[5]**0.008*x[6]**0.031*x[7]**0.015*x[8]**0.042*x[9]**0.006*x[10]**0.046*x[11]**0.025*x[12]**0.033*x[13]**0.047*x[14]**0.013*x[15]**0.019*x[16]**0.022*x[17]**0.036*x[18]**0.038*x[19]**0.005)) <= -1)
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
