"""cvxnonsep_normcon20r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  61 variables (10 integer), 21 equations, 21 slacks
Model:        40 variables, 21 constraints (0 equalities), 60 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; quadratic constraints
Reference:    -21.74914736, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_normcon20r.nl
Also in:      X3/cvxnonsep_normcon20r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(10)]
    x += [m.Var(0) for _ in range(20)]
    m.Equation(x[10]**2 - x[20] <= 0)
    m.Equation(x[11]**2 - x[21] <= 0)
    m.Equation(x[12]**2 - x[22] <= 0)
    m.Equation(x[13]**2 - x[23] <= 0)
    m.Equation(x[14]**2 - x[24] <= 0)
    m.Equation(x[15]**2 - x[25] <= 0)
    m.Equation(x[16]**2 - x[26] <= 0)
    m.Equation(x[17]**2 - x[27] <= 0)
    m.Equation(x[18]**2 - x[28] <= 0)
    m.Equation(x[19]**2 - x[29] <= 0)
    m.Equation(x[0]**2 - x[30] <= 0)
    m.Equation(x[1]**2 - x[31] <= 0)
    m.Equation(x[2]**2 - x[32] <= 0)
    m.Equation(x[3]**2 - x[33] <= 0)
    m.Equation(x[4]**2 - x[34] <= 0)
    m.Equation(x[5]**2 - x[35] <= 0)
    m.Equation(x[6]**2 - x[36] <= 0)
    m.Equation(x[7]**2 - x[37] <= 0)
    m.Equation(x[8]**2 - x[38] <= 0)
    m.Equation(x[9]**2 - x[39] <= 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32]
        + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] <= 99.9999)
    m.Minimize(-(0.29*x[0]) - 0.43*x[1] - 0.015*x[2] - 0.985*x[3] - 0.165*x[4] - 0.105*x[5] - 0.37*x[6] - 0.2*x[7]
        - 0.49*x[8] - 0.34*x[9] - 0.175*x[10] - 0.39*x[11] - 0.83*x[12] - 0.805*x[13] - 0.06*x[14]
        - 0.4*x[15] - 0.52*x[16] - 0.415*x[17] - 0.655*x[18] - 0.63*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
