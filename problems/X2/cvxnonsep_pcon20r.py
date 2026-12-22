"""cvxnonsep_pcon20r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  59 variables (10 integer), 20 equations, 20 slacks
Model:        39 variables, 20 constraints (0 equalities), 58 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: powers
Reference:    -21.5123012, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_pcon20r.nl
Also in:      X3/cvxnonsep_pcon20r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(10)]
    x += [m.Var(0) for _ in range(19)]
    m.Equation(2**(x[10] + x[11]) - x[20] <= 0)
    m.Equation(2**(x[11] + x[12]) - x[21] <= 0)
    m.Equation(2**(x[12] + x[13]) - x[22] <= 0)
    m.Equation(2**(x[13] + x[14]) - x[23] <= 0)
    m.Equation(2**(x[14] + x[15]) - x[24] <= 0)
    m.Equation(2**(x[15] + x[16]) - x[25] <= 0)
    m.Equation(2**(x[16] + x[17]) - x[26] <= 0)
    m.Equation(2**(x[17] + x[18]) - x[27] <= 0)
    m.Equation(2**(x[18] + x[19]) - x[28] <= 0)
    m.Equation(2**(x[19] + x[0]) - x[29] <= 0)
    m.Equation(2**(x[0] + x[1]) - x[30] <= 0)
    m.Equation(2**(x[1] + x[2]) - x[31] <= 0)
    m.Equation(2**(x[2] + x[3]) - x[32] <= 0)
    m.Equation(2**(x[3] + x[4]) - x[33] <= 0)
    m.Equation(2**(x[4] + x[5]) - x[34] <= 0)
    m.Equation(2**(x[5] + x[6]) - x[35] <= 0)
    m.Equation(2**(x[6] + x[7]) - x[36] <= 0)
    m.Equation(2**(x[7] + x[8]) - x[37] <= 0)
    m.Equation(2**(x[8] + x[9]) - x[38] <= 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32]
        + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] <= 240)
    m.Minimize(-(0.78*x[0]) - 0.09*x[1] - 0.27*x[2] - 0.15*x[3] - 0.28*x[4] - 0.44*x[5] - 0.53*x[6] - 0.46*x[7]
        - 0.88*x[8] - 0.15*x[9] - 0.53*x[10] - 0.65*x[11] - 0.49*x[12] - 0.82*x[13] - 0.88*x[14]
        - 0.97*x[15] - 0.53*x[16] - 0.33*x[17] - 0.11*x[18] - 0.61*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
