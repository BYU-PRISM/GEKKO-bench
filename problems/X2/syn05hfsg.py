"""syn05hfsg

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  70 variables (5 integer), 58 equations, 28 slacks
Model:        42 variables, 58 constraints (30 equalities), 128 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log division
Reference:    837.7324009, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       syn05hfsg.nl
Also in:      X3/syn05hfsg
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=7))
    x += [m.Var(0, lb=0) for _ in range(19)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation((x[2]/(0.999*x[6] + 0.001) - m.log(x[0]/(0.999*x[6] + 0.001) + 1))*(0.999*x[6] + 0.001) <= 0)
    m.Equation((x[3]/(0.999*x[7] + 0.001) - 1.2*m.log(x[1]/(0.999*x[7] + 0.001) + 1))*(0.999*x[7] + 0.001) <= 0)
    m.Equation((x[5]/(0.999*x[8] + 0.001) - 1.5*m.log(x[4]/(0.999*x[8] + 0.001) + 1))*(0.999*x[8] + 0.001) <= 0)
    m.Equation(x[9] - x[10] - x[11] == 0)
    m.Equation(x[14] - x[12] - x[13] == 0)
    m.Equation(x[14] - x[15] - x[16] == 0)
    m.Equation(x[16] - x[17] - x[18] - x[19] == 0)
    m.Equation(x[24] == 0)
    m.Equation(x[26] == 0)
    m.Equation(x[10] - x[0] - x[24] == 0)
    m.Equation(x[12] - x[2] - x[26] == 0)
    m.Equation(x[0] - 10*x[6] <= 0)
    m.Equation(10*x[6] + x[24] <= 10)
    m.Equation(x[2] - 2.39789527279837*x[6] <= 0)
    m.Equation(2.39789527279837*x[6] + x[26] <= 2.39789527279837)
    m.Equation(x[25] == 0)
    m.Equation(x[27] == 0)
    m.Equation(x[11] - x[1] - x[25] == 0)
    m.Equation(x[13] - x[3] - x[27] == 0)
    m.Equation(x[1] - 10*x[7] <= 0)
    m.Equation(10*x[7] + x[25] <= 10)
    m.Equation(x[3] - 2.87747432735804*x[7] <= 0)
    m.Equation(2.87747432735804*x[7] + x[27] <= 2.87747432735804)
    m.Equation(x[35] - 0.75*x[28] == 0)
    m.Equation(x[29] == 0)
    m.Equation(x[36] == 0)
    m.Equation(x[17] - x[28] - x[29] == 0)
    m.Equation(x[21] - x[35] - x[36] == 0)
    m.Equation(x[28] - 2.87747432735804*x[40] <= 0)
    m.Equation(x[29] + 2.87747432735804*x[40] <= 2.87747432735804)
    m.Equation(x[35] - 2.15810574551853*x[40] <= 0)
    m.Equation(x[36] + 2.15810574551853*x[40] <= 2.15810574551853)
    m.Equation(x[30] == 0)
    m.Equation(x[37] == 0)
    m.Equation(x[18] - x[4] - x[30] == 0)
    m.Equation(x[22] - x[5] - x[37] == 0)
    m.Equation(x[4] - 2.87747432735804*x[8] <= 0)
    m.Equation(2.87747432735804*x[8] + x[30] <= 2.87747432735804)
    m.Equation(x[5] - 2.03277599268042*x[8] <= 0)
    m.Equation(2.03277599268042*x[8] + x[37] <= 2.03277599268042)
    m.Equation(x[38] - x[31] == 0)
    m.Equation(x[38] - 0.5*x[33] == 0)
    m.Equation(x[32] == 0)
    m.Equation(x[34] == 0)
    m.Equation(x[39] == 0)
    m.Equation(x[19] - x[31] - x[32] == 0)
    m.Equation(x[20] - x[33] - x[34] == 0)
    m.Equation(x[23] - x[38] - x[39] == 0)
    m.Equation(x[31] - 2.87747432735804*x[41] <= 0)
    m.Equation(x[32] + 2.87747432735804*x[41] <= 2.87747432735804)
    m.Equation(x[33] - 7*x[41] <= 0)
    m.Equation(x[34] + 7*x[41] <= 7)
    m.Equation(x[38] - 3.5*x[41] <= 0)
    m.Equation(x[39] + 3.5*x[41] <= 3.5)
    m.Equation(x[6] + x[7] == 1)
    m.Equation(x[6] + x[7] - x[40] >= 0)
    m.Equation(x[6] + x[7] - x[8] >= 0)
    m.Equation(x[6] + x[7] - x[41] >= 0)
    m.Maximize(5*x[15] - 5*x[6] - 8*x[7] - 10*x[8] - 2*x[20] + 200*x[21] + 250*x[22] + 300*x[23] - 6*x[40] - 6*x[41])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
