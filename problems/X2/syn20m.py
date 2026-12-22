"""syn20m

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  167 variables (20 integer), 113 equations, 102 slacks
Model:        65 variables, 113 constraints (11 equalities), 297 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log
Reference:    924.2633105, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       syn20m.nl
Also in:      X3/syn20m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(14)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=7))
    x += [m.Var(0, lb=0) for _ in range(9)]
    x += [m.Var(0, lb=0, ub=5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(11)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(20)]
    m.Equation(x[15] + x[45] - m.log(x[0] + 1) <= 1)
    m.Equation(x[16] + x[46] - 1.2*m.log(x[1] + 1) <= 1)
    m.Equation(x[3] + x[48] - 1.5*m.log(x[2] + 1) <= 1)
    m.Equation(x[27] + x[50] - 1.25*m.log(x[4] + 1) <= 1)
    m.Equation(x[7] + x[51] - 0.9*m.log(x[5] + 1) <= 1)
    m.Equation(x[28] + x[52] - m.log(x[3] + 1) <= 1)
    m.Equation(x[31] + x[55] - 1.1*m.log(x[6] + 1) <= 1)
    m.Equation(x[37] + x[57] - m.log(x[7] + 1) <= 1)
    m.Equation(x[38] + x[58] - 0.7*m.log(x[8] + 1) <= 1)
    m.Equation(x[39] + x[59] - 0.65*m.log(x[9] + 1) <= 1)
    m.Equation(x[39] + x[59] - 0.65*m.log(x[10] + 1) <= 1)
    m.Equation(x[42] + x[62] - 0.75*m.log(x[11] + 1) <= 1)
    m.Equation(x[43] + x[63] - 0.8*m.log(x[12] + 1) <= 1)
    m.Equation(x[44] + x[64] - 0.85*m.log(x[13] + 1) <= 1)
    m.Equation(x[14] - x[0] - x[1] == 0)
    m.Equation(x[17] - x[15] - x[16] == 0)
    m.Equation(x[17] - x[18] - x[19] == 0)
    m.Equation(x[19] - x[2] - x[20] - x[21] == 0)
    m.Equation(x[23] - x[4] - x[5] == 0)
    m.Equation(x[24] - x[6] - x[25] - x[26] == 0)
    m.Equation(x[28] - x[8] - x[9] == 0)
    m.Equation(x[10] - x[29] - x[33] == 0)
    m.Equation(x[30] - x[34] - x[35] == 0)
    m.Equation(x[31] - x[11] - x[12] - x[13] == 0)
    m.Equation(x[0] - 10*x[45] <= 0)
    m.Equation(x[15] - 2.39789527279837*x[45] <= 0)
    m.Equation(x[1] - 10*x[46] <= 0)
    m.Equation(x[16] - 2.87747432735804*x[46] <= 0)
    m.Equation(x[23] - 0.75*x[20] + x[47] <= 1)
    m.Equation(x[23] - 0.75*x[20] - x[47] >= -1)
    m.Equation(x[20] - 2.87747432735804*x[47] <= 0)
    m.Equation(x[23] - 2.15810574551853*x[47] <= 0)
    m.Equation(x[2] - 2.87747432735804*x[48] <= 0)
    m.Equation(x[3] - 2.03277599268042*x[48] <= 0)
    m.Equation(x[24] - x[21] + x[49] <= 1)
    m.Equation(x[24] - x[21] - x[49] >= -1)
    m.Equation(x[24] - 0.5*x[22] + x[49] <= 1)
    m.Equation(x[24] - 0.5*x[22] - x[49] >= -1)
    m.Equation(x[21] - 2.87747432735804*x[49] <= 0)
    m.Equation(x[22] - 7*x[49] <= 0)
    m.Equation(x[24] - 3.5*x[49] <= 0)
    m.Equation(x[4] - 2.15810574551853*x[50] <= 0)
    m.Equation(x[27] - 1.43746550029693*x[50] <= 0)
    m.Equation(x[5] - 2.15810574551853*x[51] <= 0)
    m.Equation(x[7] - 1.03497516021379*x[51] <= 0)
    m.Equation(x[3] - 2.03277599268042*x[52] <= 0)
    m.Equation(x[28] - 1.10947836929589*x[52] <= 0)
    m.Equation(x[29] - 0.9*x[25] + x[53] <= 1)
    m.Equation(x[29] - 0.9*x[25] - x[53] >= -1)
    m.Equation(x[25] - 3.5*x[53] <= 0)
    m.Equation(x[29] - 3.15*x[53] <= 0)
    m.Equation(x[30] - 0.6*x[26] + x[54] <= 1)
    m.Equation(x[30] - 0.6*x[26] - x[54] >= -1)
    m.Equation(x[26] - 3.5*x[54] <= 0)
    m.Equation(x[30] - 2.1*x[54] <= 0)
    m.Equation(x[6] - 3.5*x[55] <= 0)
    m.Equation(x[31] - 1.6544851364539*x[55] <= 0)
    m.Equation(x[36] - 0.9*x[27] + x[56] <= 1)
    m.Equation(x[36] - 0.9*x[27] - x[56] >= -1)
    m.Equation(x[36] - x[32] + x[56] <= 1)
    m.Equation(x[36] - x[32] - x[56] >= -1)
    m.Equation(x[27] - 1.43746550029693*x[56] <= 0)
    m.Equation(x[32] - 5*x[56] <= 0)
    m.Equation(x[36] - 5*x[56] <= 0)
    m.Equation(x[7] - 1.03497516021379*x[57] <= 0)
    m.Equation(x[37] - 0.710483612536911*x[57] <= 0)
    m.Equation(x[8] - 1.10947836929589*x[58] <= 0)
    m.Equation(x[38] - 0.522508489006913*x[58] <= 0)
    m.Equation(x[9] - 1.10947836929589*x[59] <= 0)
    m.Equation(x[10] - 8.15*x[59] <= 0)
    m.Equation(x[39] - 1.43894002153683*x[59] <= 0)
    m.Equation(x[40] - x[34] + x[60] <= 1)
    m.Equation(x[40] - x[34] - x[60] >= -1)
    m.Equation(x[34] - 2.1*x[60] <= 0)
    m.Equation(x[40] - 2.1*x[60] <= 0)
    m.Equation(x[41] - x[35] + x[61] <= 1)
    m.Equation(x[41] - x[35] - x[61] >= -1)
    m.Equation(x[35] - 2.1*x[61] <= 0)
    m.Equation(x[41] - 2.1*x[61] <= 0)
    m.Equation(x[11] - 1.6544851364539*x[62] <= 0)
    m.Equation(x[42] - 0.732188035236726*x[62] <= 0)
    m.Equation(x[12] - 1.6544851364539*x[63] <= 0)
    m.Equation(x[43] - 0.781000570919175*x[63] <= 0)
    m.Equation(x[13] - 1.6544851364539*x[64] <= 0)
    m.Equation(x[44] - 0.829813106601623*x[64] <= 0)
    m.Equation(x[45] + x[46] == 1)
    m.Equation(x[50] - x[47] + x[51] >= 0)
    m.Equation(x[56] - x[50] >= 0)
    m.Equation(x[57] - x[51] >= 0)
    m.Equation(x[52] - x[48] >= 0)
    m.Equation(x[58] - x[52] + x[59] >= 0)
    m.Equation(x[53] - x[49] + x[54] + x[55] >= 0)
    m.Equation(x[59] - x[53] >= 0)
    m.Equation(x[60] - x[54] + x[61] >= 0)
    m.Equation(x[62] - x[55] + x[63] + x[64] >= 0)
    m.Equation(x[45] + x[46] - x[47] >= 0)
    m.Equation(x[45] + x[46] - x[48] >= 0)
    m.Equation(x[45] + x[46] - x[49] >= 0)
    m.Equation(x[47] - x[50] >= 0)
    m.Equation(x[47] - x[51] >= 0)
    m.Equation(x[48] - x[52] >= 0)
    m.Equation(x[49] - x[53] >= 0)
    m.Equation(x[49] - x[54] >= 0)
    m.Equation(x[49] - x[55] >= 0)
    m.Equation(x[50] - x[56] >= 0)
    m.Equation(x[51] - x[57] >= 0)
    m.Equation(x[52] - x[58] >= 0)
    m.Equation(x[52] - x[59] >= 0)
    m.Equation(x[54] - x[60] >= 0)
    m.Equation(x[54] - x[61] >= 0)
    m.Equation(x[55] - x[62] >= 0)
    m.Equation(x[55] - x[63] >= 0)
    m.Equation(x[55] - x[64] >= 0)
    m.Maximize(5*x[18] + 200*x[36] + 250*x[37] + 200*x[38] + 700*x[39] + 400*x[40] + 500*x[41] + 400*x[42] + 600*x[43]
        + 700*x[44] - 5*x[45] - 8*x[46] - 6*x[47] - 10*x[48] - 6*x[49] - 7*x[50] - 4*x[51] - 5*x[52]
        - 2*x[53] - 4*x[54] - 3*x[55] - 7*x[56] - 3*x[57] - 2*x[58] - 4*x[59] - 2*x[60] - 3*x[61]
        - 5*x[62] - 2*x[63] - 8*x[64])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
