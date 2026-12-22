"""cvxnonsep_normcon30r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  91 variables (15 integer), 31 equations, 31 slacks
Model:        60 variables, 31 constraints (0 equalities), 90 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; quadratic constraints
Reference:    -34.24396574, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_normcon30r.nl
Also in:      X3/cvxnonsep_normcon30r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5) for _ in range(15)]
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(15)]
    x += [m.Var(0) for _ in range(30)]
    m.Equation(x[15]**2 - x[30] <= 0)
    m.Equation(x[16]**2 - x[31] <= 0)
    m.Equation(x[17]**2 - x[32] <= 0)
    m.Equation(x[18]**2 - x[33] <= 0)
    m.Equation(x[19]**2 - x[34] <= 0)
    m.Equation(x[20]**2 - x[35] <= 0)
    m.Equation(x[21]**2 - x[36] <= 0)
    m.Equation(x[22]**2 - x[37] <= 0)
    m.Equation(x[23]**2 - x[38] <= 0)
    m.Equation(x[24]**2 - x[39] <= 0)
    m.Equation(x[25]**2 - x[40] <= 0)
    m.Equation(x[26]**2 - x[41] <= 0)
    m.Equation(x[27]**2 - x[42] <= 0)
    m.Equation(x[28]**2 - x[43] <= 0)
    m.Equation(x[29]**2 - x[44] <= 0)
    m.Equation(x[0]**2 - x[45] <= 0)
    m.Equation(x[1]**2 - x[46] <= 0)
    m.Equation(x[2]**2 - x[47] <= 0)
    m.Equation(x[3]**2 - x[48] <= 0)
    m.Equation(x[4]**2 - x[49] <= 0)
    m.Equation(x[5]**2 - x[50] <= 0)
    m.Equation(x[6]**2 - x[51] <= 0)
    m.Equation(x[7]**2 - x[52] <= 0)
    m.Equation(x[8]**2 - x[53] <= 0)
    m.Equation(x[9]**2 - x[54] <= 0)
    m.Equation(x[10]**2 - x[55] <= 0)
    m.Equation(x[11]**2 - x[56] <= 0)
    m.Equation(x[12]**2 - x[57] <= 0)
    m.Equation(x[13]**2 - x[58] <= 0)
    m.Equation(x[14]**2 - x[59] <= 0)
    m.Equation(x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42]
        + x[43] + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[54]
        + x[55] + x[56] + x[57] + x[58] + x[59] <= 99.9999)
    m.Minimize(-(0.665*x[0]) - 0.18*x[1] - 0.13*x[2] - x[3] - 0.17*x[4] - 0.035*x[5] - 0.56*x[6] - 0.88*x[7]
        - 0.67*x[8] - 0.19*x[9] - 0.37*x[10] - 0.46*x[11] - 0.98*x[12] - 0.155*x[13] - 0.855*x[14]
        - 0.95*x[15] - 0.92*x[16] - 0.055*x[17] - 0.74*x[18] - 0.27*x[19] - 0.42*x[20] - 0.55*x[21]
        - 0.945*x[22] - 0.42*x[23] - 0.985*x[24] - 0.3*x[25] - 0.7*x[26] - 0.665*x[27] - 0.54*x[28]
        - 0.7*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
