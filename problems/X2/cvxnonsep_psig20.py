"""cvxnonsep_psig20

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  20 variables (10 integer), 0 equations, 0 slacks
Model:        20 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convex; mixed integer; bounds only; functions: powers
Reference:    93.81138788, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_psig20.nl
Also in:      X3/cvxnonsep_psig20
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=10) for _ in range(10)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(10)]
    m.Minimize(20000*(x[10]**(-0.32)*x[11]**(-0.19)*x[12]**(-0.405)*x[13]**(-0.265)*x[14]**(-0.175)*x[15]**(-0.44)*x[16]**(-0.275)*x[17]**(-0.47)*x[18]**(-0.31)*x[19]**(-0.295)*x[0]**(-0.105)*x[1]**(-0.15)*x[2]**(-0.235)*x[3]**(-0.115)*x[4]**(-0.42)*x[5]**(-0.095)*x[6]**(-0.115)*x[7]**(-0.085)*x[8]**(-0.115)*x[9]**(-0.22))
        + x[10] + x[11] + x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[0] + x[1]
        + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
