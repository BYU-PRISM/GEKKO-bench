"""cvxnonsep_nsig30

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  31 variables (15 integer), 1 equation, 1 slack
Model:        30 variables, 1 constraint (0 equalities), 30 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    130.6287126, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_nsig30.nl
Also in:      X3/cvxnonsep_nsig30
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1e-05, lb=1e-05, ub=10) for _ in range(15)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(15)]
    m.Equation(-(0.2*(x[15]**0.028*x[16]**0.041*x[17]**0.047*x[18]**0.022*x[19]**0.041*x[20]**0.026*x[21]**0.052*x[22]**0.051*x[23]**0.016*x[24]**0.038*x[25]**0.036*x[26]**0.033*x[27]**0.054*x[28]**0.016*x[29]**0.02*x[0]**0.007*x[1]**0.058*x[2]**0.04*x[3]**0.03*x[4]**0.039*x[5]**0.034*x[6]**0.04*x[7]**0.034*x[8]**0.044*x[9]**0.032*x[10]**0.061*x[11]**0.013*x[12]**0.007*x[13]**0.007*x[14]**0.004)) <= -1)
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
