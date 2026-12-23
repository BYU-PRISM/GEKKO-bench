"""syn10hfsg

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  135 variables (10 integer), 112 equations, 58 slacks
Model:        77 variables, 112 constraints (54 equalities), 242 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log division
Reference:    1267.35355, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       syn10hfsg.nl
Also in:      X3/syn10hfsg
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=7))
    x += [m.Var(0, lb=0) for _ in range(43)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation((x[2]/(0.999*x[12] + 0.001) - m.log(x[0]/(0.999*x[12] + 0.001) + 1))*(0.999*x[12] + 0.001) <= 0)
    m.Equation((x[3]/(0.999*x[13] + 0.001) - 1.2*m.log(x[1]/(0.999*x[13] + 0.001) + 1))*(0.999*x[13] + 0.001) <= 0)
    m.Equation((x[5]/(0.999*x[14] + 0.001) - 1.5*m.log(x[4]/(0.999*x[14] + 0.001) + 1))*(0.999*x[14] + 0.001) <= 0)
    m.Equation((x[9]/(0.999*x[15] + 0.001) - 1.25*m.log(x[7]/(0.999*x[15] + 0.001) + 1))*(0.999*x[15] + 0.001) <= 0)
    m.Equation((x[10]/(0.999*x[16] + 0.001) - 0.9*m.log(x[8]/(0.999*x[16] + 0.001) + 1))*(0.999*x[16] + 0.001) <= 0)
    m.Equation((x[11]/(0.999*x[17] + 0.001) - m.log(x[6]/(0.999*x[17] + 0.001) + 1))*(0.999*x[17] + 0.001) <= 0)
    m.Equation(x[18] - x[19] - x[20] == 0)
    m.Equation(x[23] - x[21] - x[22] == 0)
    m.Equation(x[23] - x[24] - x[25] == 0)
    m.Equation(x[25] - x[26] - x[27] - x[28] == 0)
    m.Equation(x[30] - x[33] - x[34] == 0)
    m.Equation(x[32] - x[35] - x[36] - x[37] == 0)
    m.Equation(x[43] == 0)
    m.Equation(x[45] == 0)
    m.Equation(x[19] - x[0] - x[43] == 0)
    m.Equation(x[21] - x[2] - x[45] == 0)
    m.Equation(x[0] - 10*x[12] <= 0)
    m.Equation(10*x[12] + x[43] <= 10)
    m.Equation(x[2] - 2.39789527279837*x[12] <= 0)
    m.Equation(2.39789527279837*x[12] + x[45] <= 2.39789527279837)
    m.Equation(x[44] == 0)
    m.Equation(x[46] == 0)
    m.Equation(x[20] - x[1] - x[44] == 0)
    m.Equation(x[22] - x[3] - x[46] == 0)
    m.Equation(x[1] - 10*x[13] <= 0)
    m.Equation(10*x[13] + x[44] <= 10)
    m.Equation(x[3] - 2.87747432735804*x[13] <= 0)
    m.Equation(2.87747432735804*x[13] + x[46] <= 2.87747432735804)
    m.Equation(x[54] - 0.75*x[47] == 0)
    m.Equation(x[48] == 0)
    m.Equation(x[55] == 0)
    m.Equation(x[26] - x[47] - x[48] == 0)
    m.Equation(x[30] - x[54] - x[55] == 0)
    m.Equation(x[47] - 2.87747432735804*x[73] <= 0)
    m.Equation(x[48] + 2.87747432735804*x[73] <= 2.87747432735804)
    m.Equation(x[54] - 2.15810574551853*x[73] <= 0)
    m.Equation(x[55] + 2.15810574551853*x[73] <= 2.15810574551853)
    m.Equation(x[49] == 0)
    m.Equation(x[56] == 0)
    m.Equation(x[27] - x[4] - x[49] == 0)
    m.Equation(x[31] - x[5] - x[56] == 0)
    m.Equation(x[4] - 2.87747432735804*x[14] <= 0)
    m.Equation(2.87747432735804*x[14] + x[49] <= 2.87747432735804)
    m.Equation(x[5] - 2.03277599268042*x[14] <= 0)
    m.Equation(2.03277599268042*x[14] + x[56] <= 2.03277599268042)
    m.Equation(x[58] - x[50] == 0)
    m.Equation(x[58] - 0.5*x[52] == 0)
    m.Equation(x[51] == 0)
    m.Equation(x[53] == 0)
    m.Equation(x[59] == 0)
    m.Equation(x[28] - x[50] - x[51] == 0)
    m.Equation(x[29] - x[52] - x[53] == 0)
    m.Equation(x[32] - x[58] - x[59] == 0)
    m.Equation(x[50] - 2.87747432735804*x[74] <= 0)
    m.Equation(x[51] + 2.87747432735804*x[74] <= 2.87747432735804)
    m.Equation(x[52] - 7*x[74] <= 0)
    m.Equation(x[53] + 7*x[74] <= 7)
    m.Equation(x[58] - 3.5*x[74] <= 0)
    m.Equation(x[59] + 3.5*x[74] <= 3.5)
    m.Equation(x[60] == 0)
    m.Equation(x[66] == 0)
    m.Equation(x[33] - x[7] - x[60] == 0)
    m.Equation(x[38] - x[9] - x[66] == 0)
    m.Equation(x[7] - 2.15810574551853*x[15] <= 0)
    m.Equation(2.15810574551853*x[15] + x[60] <= 2.15810574551853)
    m.Equation(x[9] - 1.43746550029693*x[15] <= 0)
    m.Equation(1.43746550029693*x[15] + x[66] <= 1.43746550029693)
    m.Equation(x[61] == 0)
    m.Equation(x[67] == 0)
    m.Equation(x[34] - x[8] - x[61] == 0)
    m.Equation(x[39] - x[10] - x[67] == 0)
    m.Equation(x[8] - 2.15810574551853*x[16] <= 0)
    m.Equation(2.15810574551853*x[16] + x[61] <= 2.15810574551853)
    m.Equation(x[10] - 1.03497516021379*x[16] <= 0)
    m.Equation(1.03497516021379*x[16] + x[67] <= 1.03497516021379)
    m.Equation(x[57] == 0)
    m.Equation(x[68] == 0)
    m.Equation(x[31] - x[6] - x[57] == 0)
    m.Equation(x[40] - x[11] - x[68] == 0)
    m.Equation(x[6] - 2.03277599268042*x[17] <= 0)
    m.Equation(2.03277599268042*x[17] + x[57] <= 2.03277599268042)
    m.Equation(x[11] - 1.10947836929589*x[17] <= 0)
    m.Equation(1.10947836929589*x[17] + x[68] <= 1.10947836929589)
    m.Equation(x[69] - 0.9*x[62] == 0)
    m.Equation(x[63] == 0)
    m.Equation(x[70] == 0)
    m.Equation(x[35] - x[62] - x[63] == 0)
    m.Equation(x[41] - x[69] - x[70] == 0)
    m.Equation(x[62] - 3.5*x[75] <= 0)
    m.Equation(x[63] + 3.5*x[75] <= 3.5)
    m.Equation(x[69] - 3.15*x[75] <= 0)
    m.Equation(x[70] + 3.15*x[75] <= 3.15)
    m.Equation(x[71] - 0.6*x[64] == 0)
    m.Equation(x[65] == 0)
    m.Equation(x[72] == 0)
    m.Equation(x[36] - x[64] - x[65] == 0)
    m.Equation(x[42] - x[71] - x[72] == 0)
    m.Equation(x[64] - 3.5*x[76] <= 0)
    m.Equation(x[65] + 3.5*x[76] <= 3.5)
    m.Equation(x[71] - 2.1*x[76] <= 0)
    m.Equation(x[72] + 2.1*x[76] <= 2.1)
    m.Equation(x[12] + x[13] == 1)
    m.Equation(x[15] + x[16] - x[73] >= 0)
    m.Equation(x[17] - x[14] >= 0)
    m.Equation(x[12] + x[13] - x[73] >= 0)
    m.Equation(x[12] + x[13] - x[14] >= 0)
    m.Equation(x[12] + x[13] - x[74] >= 0)
    m.Equation(x[73] - x[15] >= 0)
    m.Equation(x[73] - x[16] >= 0)
    m.Equation(x[14] - x[17] >= 0)
    m.Equation(x[74] - x[75] >= 0)
    m.Equation(x[74] - x[76] >= 0)
    m.Maximize(5*x[24] - 5*x[12] - 8*x[13] - 10*x[14] - 7*x[15] - 4*x[16] - 5*x[17] - 2*x[29] + 200*x[37] + 250*x[38]
        + 200*x[39] + 200*x[40] + 500*x[41] + 350*x[42] - 6*x[73] - 6*x[74] - 2*x[75] - 4*x[76])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
