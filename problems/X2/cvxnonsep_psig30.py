"""cvxnonsep_psig30

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  30 variables (15 integer), 0 equations, 0 slacks
Model:        30 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; mixed integer; bounds only; functions: powers
Reference:    78.99885434, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_psig30.nl
Also in:      X3/cvxnonsep_psig30
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=10) for _ in range(15)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(15)]
    m.Minimize(30000*(x[15]**(-0.48)*x[16]**(-0.275)*x[17]**(-0.26)*x[18]**(-0.215)*x[19]**(-0.245)*x[20]**(-0.31)*x[21]**(-0.34)*x[22]**(-0.2)*x[23]**(-0.185)*x[24]**(-0.495)*x[25]**(-0.02)*x[26]**(-0.445)*x[27]**(-0.455)*x[28]**(-0.4)*x[29]**(-0.05)*x[0]**(-0.13)*x[1]**(-0.17)*x[2]**(-0.34)*x[3]**(-0.07)*x[4]**(-0.36)*x[5]**(-0.05)*x[6]**(-0.325)*x[7]**(-0.245)*x[8]**(-0.39)*x[9]**(-0.36)*x[10]**(-0.45)*x[11]**(-0.445)*x[12]**(-0.165)*x[13]**(-0.35)*x[14]**(-0.1))
        + x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26]
        + x[27] + x[28] + x[29] + x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9]
        + x[10] + x[11] + x[12] + x[13] + x[14])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
