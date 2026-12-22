"""cvxnonsep_pcon30

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  31 variables (15 integer), 1 equation, 1 slack
Model:        30 variables, 1 constraint (0 equalities), 30 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    -35.9868423, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_pcon30.nl
Also in:      X3/cvxnonsep_pcon30
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(15)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(15)]
    m.Equation((2**(x[15] + x[16]) + 2**(x[16] + x[17]) + 2**(x[17] + x[18]) + 2**(x[18] + x[19]) + 2**(x[19] + x[20])
        + 2**(x[20] + x[21]) + 2**(x[21] + x[22]) + 2**(x[22] + x[23]) + 2**(x[23] + x[24])
        + 2**(x[24] + x[25]) + 2**(x[25] + x[26]) + 2**(x[26] + x[27]) + 2**(x[27] + x[28])
        + 2**(x[28] + x[29]) + 2**(x[29] + x[0]) + 2**(x[0] + x[1]) + 2**(x[1] + x[2]) + 2**(x[2] + x[3])
        + 2**(x[3] + x[4]) + 2**(x[4] + x[5]) + 2**(x[5] + x[6]) + 2**(x[6] + x[7]) + 2**(x[7] + x[8])
        + 2**(x[8] + x[9]) + 2**(x[9] + x[10]) + 2**(x[10] + x[11]) + 2**(x[11] + x[12])
        + 2**(x[12] + x[13]) + 2**(x[13] + x[14]))**2 <= 129600)
    m.Minimize(-(0.78*x[0]) - 0.68*x[1] - 0.01*x[2] - 0.6*x[3] - 0.39*x[4] - 0.92*x[5] - 0.1*x[6] - 0.46*x[7]
        - 0.77*x[8] - 0.32*x[9] - 0.78*x[10] - 0.37*x[11] - 0.78*x[12] - 0.47*x[13] - 0.04*x[14]
        - 0.52*x[15] - 0.94*x[16] - 0.64*x[17] - 0.96*x[18] - 0.24*x[19] - 0.68*x[20] - 0.29*x[21]
        - 0.67*x[22] - 0.7*x[23] - 0.07*x[24] - 0.25*x[25] - 0.22*x[26] - 0.67*x[27] - 0.84*x[28]
        - 0.34*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
