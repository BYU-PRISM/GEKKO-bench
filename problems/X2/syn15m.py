"""syn15m

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  133 variables (15 integer), 89 equations, 78 slacks
Model:        55 variables, 89 constraints (11 equalities), 234 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log
Reference:    853.2847292, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       syn15m.nl
Also in:      X3/syn15m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(11)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=7))
    x += [m.Var(0, lb=0) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    m.Equation(x[12] + x[40] - m.log(x[0] + 1) <= 1)
    m.Equation(x[13] + x[41] - 1.2*m.log(x[1] + 1) <= 1)
    m.Equation(x[3] + x[43] - 1.5*m.log(x[2] + 1) <= 1)
    m.Equation(x[24] + x[45] - 1.25*m.log(x[4] + 1) <= 1)
    m.Equation(x[7] + x[46] - 0.9*m.log(x[5] + 1) <= 1)
    m.Equation(x[25] + x[47] - m.log(x[3] + 1) <= 1)
    m.Equation(x[28] + x[50] - 1.1*m.log(x[6] + 1) <= 1)
    m.Equation(x[37] + x[52] - m.log(x[7] + 1) <= 1)
    m.Equation(x[38] + x[53] - 0.7*m.log(x[8] + 1) <= 1)
    m.Equation(x[39] + x[54] - 0.65*m.log(x[9] + 1) <= 1)
    m.Equation(x[39] + x[54] - 0.65*m.log(x[10] + 1) <= 1)
    m.Equation(x[11] - x[0] - x[1] == 0)
    m.Equation(x[14] - x[12] - x[13] == 0)
    m.Equation(x[14] - x[15] - x[16] == 0)
    m.Equation(x[16] - x[2] - x[17] - x[18] == 0)
    m.Equation(x[20] - x[4] - x[5] == 0)
    m.Equation(x[21] - x[6] - x[22] - x[23] == 0)
    m.Equation(x[25] - x[8] - x[9] == 0)
    m.Equation(x[10] - x[26] - x[30] == 0)
    m.Equation(x[27] - x[31] - x[32] == 0)
    m.Equation(x[28] - x[33] - x[34] - x[35] == 0)
    m.Equation(x[0] - 10*x[40] <= 0)
    m.Equation(x[12] - 2.39789527279837*x[40] <= 0)
    m.Equation(x[1] - 10*x[41] <= 0)
    m.Equation(x[13] - 2.87747432735804*x[41] <= 0)
    m.Equation(x[20] - 0.75*x[17] + x[42] <= 1)
    m.Equation(x[20] - 0.75*x[17] - x[42] >= -1)
    m.Equation(x[17] - 2.87747432735804*x[42] <= 0)
    m.Equation(x[20] - 2.15810574551853*x[42] <= 0)
    m.Equation(x[2] - 2.87747432735804*x[43] <= 0)
    m.Equation(x[3] - 2.03277599268042*x[43] <= 0)
    m.Equation(x[21] - x[18] + x[44] <= 1)
    m.Equation(x[21] - x[18] - x[44] >= -1)
    m.Equation(x[21] - 0.5*x[19] + x[44] <= 1)
    m.Equation(x[21] - 0.5*x[19] - x[44] >= -1)
    m.Equation(x[18] - 2.87747432735804*x[44] <= 0)
    m.Equation(x[19] - 7*x[44] <= 0)
    m.Equation(x[21] - 3.5*x[44] <= 0)
    m.Equation(x[4] - 2.15810574551853*x[45] <= 0)
    m.Equation(x[24] - 1.43746550029693*x[45] <= 0)
    m.Equation(x[5] - 2.15810574551853*x[46] <= 0)
    m.Equation(x[7] - 1.03497516021379*x[46] <= 0)
    m.Equation(x[3] - 2.03277599268042*x[47] <= 0)
    m.Equation(x[25] - 1.10947836929589*x[47] <= 0)
    m.Equation(x[26] - 0.9*x[22] + x[48] <= 1)
    m.Equation(x[26] - 0.9*x[22] - x[48] >= -1)
    m.Equation(x[22] - 3.5*x[48] <= 0)
    m.Equation(x[26] - 3.15*x[48] <= 0)
    m.Equation(x[27] - 0.6*x[23] + x[49] <= 1)
    m.Equation(x[27] - 0.6*x[23] - x[49] >= -1)
    m.Equation(x[23] - 3.5*x[49] <= 0)
    m.Equation(x[27] - 2.1*x[49] <= 0)
    m.Equation(x[6] - 3.5*x[50] <= 0)
    m.Equation(x[28] - 1.6544851364539*x[50] <= 0)
    m.Equation(x[36] - 0.9*x[24] + x[51] <= 1)
    m.Equation(x[36] - 0.9*x[24] - x[51] >= -1)
    m.Equation(x[36] - x[29] + x[51] <= 1)
    m.Equation(x[36] - x[29] - x[51] >= -1)
    m.Equation(x[24] - 1.43746550029693*x[51] <= 0)
    m.Equation(x[29] - 5*x[51] <= 0)
    m.Equation(x[36] - 5*x[51] <= 0)
    m.Equation(x[7] - 1.03497516021379*x[52] <= 0)
    m.Equation(x[37] - 0.710483612536911*x[52] <= 0)
    m.Equation(x[8] - 1.10947836929589*x[53] <= 0)
    m.Equation(x[38] - 0.522508489006913*x[53] <= 0)
    m.Equation(x[9] - 1.10947836929589*x[54] <= 0)
    m.Equation(x[10] - 8.15*x[54] <= 0)
    m.Equation(x[39] - 1.43894002153683*x[54] <= 0)
    m.Equation(x[40] + x[41] == 1)
    m.Equation(x[45] - x[42] + x[46] >= 0)
    m.Equation(x[51] - x[45] >= 0)
    m.Equation(x[52] - x[46] >= 0)
    m.Equation(x[47] - x[43] >= 0)
    m.Equation(x[53] - x[47] + x[54] >= 0)
    m.Equation(x[48] - x[44] + x[49] + x[50] >= 0)
    m.Equation(x[54] - x[48] >= 0)
    m.Equation(x[40] + x[41] - x[42] >= 0)
    m.Equation(x[40] + x[41] - x[43] >= 0)
    m.Equation(x[40] + x[41] - x[44] >= 0)
    m.Equation(x[42] - x[45] >= 0)
    m.Equation(x[42] - x[46] >= 0)
    m.Equation(x[43] - x[47] >= 0)
    m.Equation(x[44] - x[48] >= 0)
    m.Equation(x[44] - x[49] >= 0)
    m.Equation(x[44] - x[50] >= 0)
    m.Equation(x[45] - x[51] >= 0)
    m.Equation(x[46] - x[52] >= 0)
    m.Equation(x[47] - x[53] >= 0)
    m.Equation(x[47] - x[54] >= 0)
    m.Maximize(5*x[15] + 500*x[27] + 350*x[28] + 200*x[36] + 250*x[37] + 200*x[38] + 200*x[39] - 5*x[40] - 8*x[41]
        - 6*x[42] - 10*x[43] - 6*x[44] - 7*x[45] - 4*x[46] - 5*x[47] - 2*x[48] - 4*x[49] - 3*x[50]
        - 7*x[51] - 3*x[52] - 2*x[53] - 4*x[54])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
