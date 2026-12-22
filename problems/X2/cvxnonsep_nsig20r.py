"""cvxnonsep_nsig20r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  61 variables (10 integer), 21 equations, 21 slacks
Model:        40 variables, 21 constraints (0 equalities), 60 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: log
Reference:    80.94929546, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_nsig20r.nl
Also in:      X3/cvxnonsep_nsig20r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1e-05, lb=1e-05, ub=10) for _ in range(10)]
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(10)]
    x += [m.Var(0) for _ in range(20)]
    m.Equation(-x[20] - 0.065*m.log(x[10]) <= 0)
    m.Equation(-x[21] - 0.004*m.log(x[11]) <= 0)
    m.Equation(-x[22] - 0.084*m.log(x[12]) <= 0)
    m.Equation(-x[23] - 0.093*m.log(x[13]) <= 0)
    m.Equation(-x[24] - 0.06*m.log(x[14]) <= 0)
    m.Equation(-x[25] - 0.075*m.log(x[15]) <= 0)
    m.Equation(-x[26] - 0.074*m.log(x[16]) <= 0)
    m.Equation(-x[27] - 0.039*m.log(x[17]) <= 0)
    m.Equation(-x[28] - 0.065*m.log(x[18]) <= 0)
    m.Equation(-x[29] - 0.017*m.log(x[19]) <= 0)
    m.Equation(-x[30] - 0.07*m.log(x[0]) <= 0)
    m.Equation(-x[31] - 0.03*m.log(x[1]) <= 0)
    m.Equation(-x[32] - 0.028*m.log(x[2]) <= 0)
    m.Equation(-x[33] - 0.005*m.log(x[3]) <= 0)
    m.Equation(-x[34] - 0.01*m.log(x[4]) <= 0)
    m.Equation(-x[35] - 0.082*m.log(x[5]) <= 0)
    m.Equation(-x[36] - 0.069*m.log(x[6]) <= 0)
    m.Equation(-x[37] - 0.032*m.log(x[7]) <= 0)
    m.Equation(-x[38] - 0.095*m.log(x[8]) <= 0)
    m.Equation(-x[39] - 0.003*m.log(x[9]) <= 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32]
        + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] <= -1.6094379124341)
    m.Minimize(1.68*x[0] + 0.51*x[1] + 1.63*x[2] + 0.49*x[3] + 1.86*x[4] + 0.7*x[5] + 0.39*x[6] + 0.5*x[7] + 1.23*x[8]
        + 0.95*x[9] + 1.5*x[10] + 0.51*x[11] + 1.01*x[12] + 1.4*x[13] + 1.78*x[14] + 1.92*x[15]
        + 1.09*x[16] + 0.48*x[17] + 0.67*x[18] + 0.52*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
