"""syn10m

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  82 variables (10 integer), 54 equations, 47 slacks
Model:        35 variables, 54 constraints (7 equalities), 148 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log
Reference:    1267.35355, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       syn10m.nl
Also in:      X3/syn10m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=7))
    x += [m.Var(0, lb=0) for _ in range(10)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(x[7] + x[25] - m.log(x[0] + 1) <= 1)
    m.Equation(x[8] + x[26] - 1.2*m.log(x[1] + 1) <= 1)
    m.Equation(x[3] + x[28] - 1.5*m.log(x[2] + 1) <= 1)
    m.Equation(x[20] + x[30] - 1.25*m.log(x[4] + 1) <= 1)
    m.Equation(x[21] + x[31] - 0.9*m.log(x[5] + 1) <= 1)
    m.Equation(x[22] + x[32] - m.log(x[3] + 1) <= 1)
    m.Equation(x[6] - x[0] - x[1] == 0)
    m.Equation(x[9] - x[7] - x[8] == 0)
    m.Equation(x[9] - x[10] - x[11] == 0)
    m.Equation(x[11] - x[2] - x[12] - x[13] == 0)
    m.Equation(x[15] - x[4] - x[5] == 0)
    m.Equation(x[16] - x[17] - x[18] - x[19] == 0)
    m.Equation(x[0] - 10*x[25] <= 0)
    m.Equation(x[7] - 2.39789527279837*x[25] <= 0)
    m.Equation(x[1] - 10*x[26] <= 0)
    m.Equation(x[8] - 2.87747432735804*x[26] <= 0)
    m.Equation(x[15] - 0.75*x[12] + x[27] <= 1)
    m.Equation(x[15] - 0.75*x[12] - x[27] >= -1)
    m.Equation(x[12] - 2.87747432735804*x[27] <= 0)
    m.Equation(x[15] - 2.15810574551853*x[27] <= 0)
    m.Equation(x[2] - 2.87747432735804*x[28] <= 0)
    m.Equation(x[3] - 2.03277599268042*x[28] <= 0)
    m.Equation(x[16] - x[13] + x[29] <= 1)
    m.Equation(x[16] - x[13] - x[29] >= -1)
    m.Equation(x[16] - 0.5*x[14] + x[29] <= 1)
    m.Equation(x[16] - 0.5*x[14] - x[29] >= -1)
    m.Equation(x[13] - 2.87747432735804*x[29] <= 0)
    m.Equation(x[14] - 7*x[29] <= 0)
    m.Equation(x[16] - 3.5*x[29] <= 0)
    m.Equation(x[4] - 2.15810574551853*x[30] <= 0)
    m.Equation(x[20] - 1.43746550029693*x[30] <= 0)
    m.Equation(x[5] - 2.15810574551853*x[31] <= 0)
    m.Equation(x[21] - 1.03497516021379*x[31] <= 0)
    m.Equation(x[3] - 2.03277599268042*x[32] <= 0)
    m.Equation(x[22] - 1.10947836929589*x[32] <= 0)
    m.Equation(x[23] - 0.9*x[17] + x[33] <= 1)
    m.Equation(x[23] - 0.9*x[17] - x[33] >= -1)
    m.Equation(x[17] - 3.5*x[33] <= 0)
    m.Equation(x[23] - 3.15*x[33] <= 0)
    m.Equation(x[24] - 0.6*x[18] + x[34] <= 1)
    m.Equation(x[24] - 0.6*x[18] - x[34] >= -1)
    m.Equation(x[18] - 3.5*x[34] <= 0)
    m.Equation(x[24] - 2.1*x[34] <= 0)
    m.Equation(x[25] + x[26] == 1)
    m.Equation(x[30] - x[27] + x[31] >= 0)
    m.Equation(x[32] - x[28] >= 0)
    m.Equation(x[25] + x[26] - x[27] >= 0)
    m.Equation(x[25] + x[26] - x[28] >= 0)
    m.Equation(x[25] + x[26] - x[29] >= 0)
    m.Equation(x[27] - x[30] >= 0)
    m.Equation(x[27] - x[31] >= 0)
    m.Equation(x[28] - x[32] >= 0)
    m.Equation(x[29] - x[33] >= 0)
    m.Equation(x[29] - x[34] >= 0)
    m.Maximize(5*x[10] - 2*x[14] + 200*x[19] + 250*x[20] + 200*x[21] + 200*x[22] + 500*x[23] + 350*x[24] - 5*x[25]
        - 8*x[26] - 6*x[27] - 10*x[28] - 6*x[29] - 7*x[30] - 4*x[31] - 5*x[32] - 2*x[33] - 4*x[34])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
