"""syn05m

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, maximize
Solver size:  43 variables (5 integer), 28 equations, 23 slacks
Model:        20 variables, 28 constraints (5 equalities), 80 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: log
Reference:    837.7324009, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       syn05m.nl
Also in:      X3/syn05m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=10))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=7))
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    m.Equation(x[4] + x[15] - m.log(x[0] + 1) <= 1)
    m.Equation(x[5] + x[16] - 1.2*m.log(x[1] + 1) <= 1)
    m.Equation(x[13] + x[18] - 1.5*m.log(x[2] + 1) <= 1)
    m.Equation(x[3] - x[0] - x[1] == 0)
    m.Equation(x[6] - x[4] - x[5] == 0)
    m.Equation(x[6] - x[7] - x[8] == 0)
    m.Equation(x[8] - x[2] - x[9] - x[10] == 0)
    m.Equation(x[0] - 10*x[15] <= 0)
    m.Equation(x[4] - 2.39789527279837*x[15] <= 0)
    m.Equation(x[1] - 10*x[16] <= 0)
    m.Equation(x[5] - 2.87747432735804*x[16] <= 0)
    m.Equation(x[12] - 0.75*x[9] + x[17] <= 1)
    m.Equation(x[12] - 0.75*x[9] - x[17] >= -1)
    m.Equation(x[9] - 2.87747432735804*x[17] <= 0)
    m.Equation(x[12] - 2.15810574551853*x[17] <= 0)
    m.Equation(x[2] - 2.87747432735804*x[18] <= 0)
    m.Equation(x[13] - 2.03277599268042*x[18] <= 0)
    m.Equation(x[14] - x[10] + x[19] <= 1)
    m.Equation(x[14] - x[10] - x[19] >= -1)
    m.Equation(x[14] - 0.5*x[11] + x[19] <= 1)
    m.Equation(x[14] - 0.5*x[11] - x[19] >= -1)
    m.Equation(x[10] - 2.87747432735804*x[19] <= 0)
    m.Equation(x[11] - 7*x[19] <= 0)
    m.Equation(x[14] - 3.5*x[19] <= 0)
    m.Equation(x[15] + x[16] == 1)
    m.Equation(x[15] + x[16] - x[17] >= 0)
    m.Equation(x[15] + x[16] - x[18] >= 0)
    m.Equation(x[15] + x[16] - x[19] >= 0)
    m.Maximize(5*x[7] - 2*x[11] + 200*x[12] + 250*x[13] + 300*x[14] - 5*x[15] - 8*x[16] - 6*x[17] - 10*x[18] - 6*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
