"""cvxnonsep_psig30r

Set:          X2, MINLPLib
Application:  Test Problem
Type:         MINLP, minimize
Solver size:  94 variables (15 integer), 32 equations, 32 slacks
Model:        62 variables, 32 constraints (0 equalities), 93 linear or quadratic nonzeros
Features:     convex; mixed integer; inequality constraints only; nonlinear constraints; functions: log
Reference:    78.99885434, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       cvxnonsep_psig30r.nl
Also in:      X3/cvxnonsep_psig30r
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=1, ub=10) for _ in range(15)]
    x.append(m.Var(1e-10, lb=1e-10))
    x += [m.Var(1, lb=1, ub=10, integer=integer) for _ in range(15)]
    x += [m.Var(0, ub=0) for _ in range(30)]
    x.append(m.Var(0))
    m.Equation(-x[31] - 0.48*m.log(x[16]) <= 0)
    m.Equation(-x[32] - 0.275*m.log(x[17]) <= 0)
    m.Equation(-x[33] - 0.26*m.log(x[18]) <= 0)
    m.Equation(-x[34] - 0.215*m.log(x[19]) <= 0)
    m.Equation(-x[35] - 0.245*m.log(x[20]) <= 0)
    m.Equation(-x[36] - 0.31*m.log(x[21]) <= 0)
    m.Equation(-x[37] - 0.34*m.log(x[22]) <= 0)
    m.Equation(-x[38] - 0.2*m.log(x[23]) <= 0)
    m.Equation(-x[39] - 0.185*m.log(x[24]) <= 0)
    m.Equation(-x[40] - 0.495*m.log(x[25]) <= 0)
    m.Equation(-x[41] - 0.02*m.log(x[26]) <= 0)
    m.Equation(-x[42] - 0.445*m.log(x[27]) <= 0)
    m.Equation(-x[43] - 0.455*m.log(x[28]) <= 0)
    m.Equation(-x[44] - 0.4*m.log(x[29]) <= 0)
    m.Equation(-x[45] - 0.05*m.log(x[30]) <= 0)
    m.Equation(-x[46] - 0.13*m.log(x[0]) <= 0)
    m.Equation(-x[47] - 0.17*m.log(x[1]) <= 0)
    m.Equation(-x[48] - 0.34*m.log(x[2]) <= 0)
    m.Equation(-x[49] - 0.07*m.log(x[3]) <= 0)
    m.Equation(-x[50] - 0.36*m.log(x[4]) <= 0)
    m.Equation(-x[51] - 0.05*m.log(x[5]) <= 0)
    m.Equation(-x[52] - 0.325*m.log(x[6]) <= 0)
    m.Equation(-x[53] - 0.245*m.log(x[7]) <= 0)
    m.Equation(-x[54] - 0.39*m.log(x[8]) <= 0)
    m.Equation(-x[55] - 0.36*m.log(x[9]) <= 0)
    m.Equation(-x[56] - 0.45*m.log(x[10]) <= 0)
    m.Equation(-x[57] - 0.445*m.log(x[11]) <= 0)
    m.Equation(-x[58] - 0.165*m.log(x[12]) <= 0)
    m.Equation(-x[59] - 0.35*m.log(x[13]) <= 0)
    m.Equation(-x[60] - 0.1*m.log(x[14]) <= 0)
    m.Equation(-x[61] - m.log(x[15]) <= 0)
    m.Equation(x[31] + x[32] + x[33] + x[34] + x[35] + x[36] + x[37] + x[38] + x[39] + x[40] + x[41] + x[42] + x[43]
        + x[44] + x[45] + x[46] + x[47] + x[48] + x[49] + x[50] + x[51] + x[52] + x[53] + x[54] + x[55]
        + x[56] + x[57] + x[58] + x[59] + x[60] + x[61] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + 30000*x[15] + x[16] + x[17] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[24]
        + x[25] + x[26] + x[27] + x[28] + x[29] + x[30])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
