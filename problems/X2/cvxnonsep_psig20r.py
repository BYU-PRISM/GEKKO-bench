"""cvxnonsep_psig20r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  64 variables (10 integer), 22 equations, 22 slacks
Model:        42 variables, 22 constraints (0 equalities), 63 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: log
Reference:    95.89738736, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_psig20r.nl
Also in:      X3/cvxnonsep_psig20r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=10) for _ in range(10)]
    x.append(m.Var(1e-08, lb=1e-08))
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(10)]
    x += [m.Var(0, ub=0) for _ in range(20)]
    x.append(m.Var(0))
    m.Equation(-x[21] - 0.32*m.log(x[11]) <= 0)
    m.Equation(-x[22] - 0.19*m.log(x[12]) <= 0)
    m.Equation(-x[23] - 0.405*m.log(x[13]) <= 0)
    m.Equation(-x[24] - 0.265*m.log(x[14]) <= 0)
    m.Equation(-x[25] - 0.175*m.log(x[15]) <= 0)
    m.Equation(-x[26] - 0.44*m.log(x[16]) <= 0)
    m.Equation(-x[27] - 0.275*m.log(x[17]) <= 0)
    m.Equation(-x[28] - 0.47*m.log(x[18]) <= 0)
    m.Equation(-x[29] - 0.31*m.log(x[19]) <= 0)
    m.Equation(-x[30] - 0.295*m.log(x[20]) <= 0)
    m.Equation(-x[31] - 0.105*m.log(x[0]) <= 0)
    m.Equation(-x[32] - 0.15*m.log(x[1]) <= 0)
    m.Equation(-x[33] - 0.235*m.log(x[2]) <= 0)
    m.Equation(-x[34] - 0.115*m.log(x[3]) <= 0)
    m.Equation(-x[35] - 0.42*m.log(x[4]) <= 0)
    m.Equation(-x[36] - 0.095*m.log(x[5]) <= 0)
    m.Equation(-x[37] - 0.115*m.log(x[6]) <= 0)
    m.Equation(-x[38] - 0.085*m.log(x[7]) <= 0)
    m.Equation(-x[39] - 0.115*m.log(x[8]) <= 0)
    m.Equation(-x[40] - 0.022*m.log(x[9]) <= 0)
    m.Equation(-x[41] - m.log(x[10]) <= 0)
    m.Equation(x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33]
        + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + 20000*x[10] + x[11] + x[12]
        + x[13] + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] + x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
