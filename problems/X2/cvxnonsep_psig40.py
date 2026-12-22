"""cvxnonsep_psig40

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  40 variables (20 integer), 0 equations, 0 slacks
Model:        40 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; mixed integer; bounds only; functions: powers
Reference:    85.49576764, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_psig40.nl
Also in:      X3/cvxnonsep_psig40
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=10) for _ in range(20)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(20)]
    m.Minimize(40000*(x[20]**(-0.015)*x[21]**(-0.37)*x[22]**(-0.25)*x[23]**(-0.24)*x[24]**(-0.45)*x[25]**(-0.305)*x[26]**(-0.31)*x[27]**(-0.43)*x[28]**(-0.405)*x[29]**(-0.29)*x[30]**(-0.09)*x[31]**(-0.12)*x[32]**(-0.445)*x[33]**(-0.015)*x[34]**(-0.245)*x[35]**(-0.085)*x[36]**(-0.49)*x[37]**(-0.355)*x[38]**(-0.25)*x[39]**(-0.235)*x[0]**(-0.03)*x[1]**(-0.34)*x[2]**(-0.02)*x[3]**(-0.035)*x[4]**(-0.26)*x[5]**(-0.05)*x[6]**(-0.41)*x[7]**(-0.41)*x[8]**(-0.36)*x[9]**(-0.075)*x[9]**(-0.36)*x[10]**(-0.33)*x[11]**(-0.26)*x[12]**(-0.485)*x[13]**(-0.325)*x[14]**(-0.4)*x[15]**(-0.225)*x[16]**(-0.215)*x[17]**(-0.415)*x[18]**(-0.04)*x[19]**(-0.065))
        + x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31]
        + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[0] + x[1] + x[2] + x[3] + x[4]
        + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16] + x[17]
        + x[18] + x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
