"""fac1

Set:          X2, MINLPLib
Application:  Multi-commodity capacity facility location-allocation
Type:         MINLP, minimize
Solver size:  30 variables (6 integer), 18 equations, 8 slacks
Model:        22 variables, 18 constraints (10 equalities), 58 linear or quadratic nonzeros
Features:     convex; mixed binary; functions: powers
Reference:    160912612.4, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       fac1.nl
Also in:      X1/fac1, X3/fac1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=300) for _ in range(16)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(x[0] + x[2] + x[4] + x[6] <= 100)
    m.Equation(x[1] + x[3] + x[5] + x[7] <= 200)
    m.Equation(x[8] + x[10] + x[12] + x[14] <= 150)
    m.Equation(x[9] + x[11] + x[13] + x[15] <= 120)
    m.Equation(x[0] + x[8] - 120*x[16] == 0)
    m.Equation(x[1] + x[9] - 140*x[16] == 0)
    m.Equation(x[2] + x[10] - 130*x[17] == 0)
    m.Equation(x[3] + x[11] - 180*x[17] == 0)
    m.Equation(x[4] + x[12] - 120*x[18] == 0)
    m.Equation(x[5] + x[13] - 140*x[18] == 0)
    m.Equation(x[6] + x[14] - 130*x[19] == 0)
    m.Equation(x[7] + x[15] - 180*x[19] == 0)
    m.Equation(260*x[16] + 310*x[17] - 2500*x[20] <= 0)
    m.Equation(260*x[18] + 310*x[19] - 3200*x[21] <= 0)
    m.Equation(260*x[16] + 310*x[17] - 50*x[20] >= 0)
    m.Equation(260*x[18] + 310*x[19] - 50*x[21] >= 0)
    m.Equation(x[16] + x[18] == 1)
    m.Equation(x[17] + x[19] == 1)
    m.Minimize(2000*x[20] + 2500*x[21] + 50*(x[0] + x[1] + x[2] + x[3] + x[8] + x[9] + x[10] + x[11])**2.5
        + 70*(x[4] + x[5] + x[6] + x[7] + x[12] + x[13] + x[14] + x[15])**2.5 + 10*x[0] + 15*x[1]
        + 20*x[2] + 10*x[3] + 5*x[4] + 5*x[5] + 30*x[6] + 10*x[7] + 25*x[8] + 20*x[9] + 15*x[10]
        + 20*x[11] + 30*x[12] + 10*x[13] + 10*x[14] + 30*x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
