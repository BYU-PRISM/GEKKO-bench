"""meanvarx

Set:          X2, MINLPLib
Application:  Financial Optimization
Type:         MIQP, minimize
Solver size:  71 variables (14 integer), 44 equations, 36 slacks
Model:        35 variables, 44 constraints (8 equalities), 103 linear or quadratic nonzeros
Features:     convex; mixed binary
Reference:    14.36923211, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       meanvarx.nl
Also in:      X3/meanvarx
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(21)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] == 1)
    m.Equation(x[0] - x[7] + x[14] == 0.2)
    m.Equation(x[1] - x[8] + x[15] == 0.2)
    m.Equation(x[2] - x[9] + x[16] == 0)
    m.Equation(x[3] - x[10] + x[17] == 0)
    m.Equation(x[4] - x[11] + x[18] == 0.2)
    m.Equation(x[5] - x[12] + x[19] == 0.2)
    m.Equation(x[6] - x[13] + x[20] == 0.2)
    m.Equation(x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13] <= 0.3)
    m.Equation(x[7] - 0.11*x[21] <= 0)
    m.Equation(x[8] - 0.1*x[22] <= 0)
    m.Equation(x[9] - 0.07*x[23] <= 0)
    m.Equation(x[10] - 0.11*x[24] <= 0)
    m.Equation(x[11] - 0.2*x[25] <= 0)
    m.Equation(x[12] - 0.1*x[26] <= 0)
    m.Equation(x[13] - 0.1*x[27] <= 0)
    m.Equation(x[7] - 0.03*x[21] >= 0)
    m.Equation(x[8] - 0.04*x[22] >= 0)
    m.Equation(x[9] - 0.04*x[23] >= 0)
    m.Equation(x[10] - 0.03*x[24] >= 0)
    m.Equation(x[11] - 0.03*x[25] >= 0)
    m.Equation(x[12] - 0.03*x[26] >= 0)
    m.Equation(x[13] - 0.03*x[27] >= 0)
    m.Equation(x[14] - 0.2*x[28] <= 0)
    m.Equation(x[15] - 0.15*x[29] <= 0)
    m.Equation(x[16] <= 0)
    m.Equation(x[17] <= 0)
    m.Equation(x[18] - 0.1*x[32] <= 0)
    m.Equation(x[19] - 0.15*x[33] <= 0)
    m.Equation(x[20] - 0.2*x[34] <= 0)
    m.Equation(x[14] - 0.02*x[28] >= 0)
    m.Equation(x[15] - 0.02*x[29] >= 0)
    m.Equation(x[16] - 0.04*x[30] >= 0)
    m.Equation(x[17] - 0.04*x[31] >= 0)
    m.Equation(x[18] - 0.04*x[32] >= 0)
    m.Equation(x[19] - 0.04*x[33] >= 0)
    m.Equation(x[20] - 0.04*x[34] >= 0)
    m.Equation(x[21] + x[28] <= 1)
    m.Equation(x[22] + x[29] <= 1)
    m.Equation(x[23] + x[30] <= 1)
    m.Equation(x[24] + x[31] <= 1)
    m.Equation(x[25] + x[32] <= 1)
    m.Equation(x[26] + x[33] <= 1)
    m.Equation(x[27] + x[34] <= 1)
    m.Minimize(42.18*(x[0]*x[0]) + 40.36*(x[0]*x[1]) + 21.76*(x[0]*x[2]) + 10.6*(x[0]*x[3]) + 24.64*(x[0]*x[4])
        + 47.68*(x[0]*x[5]) + 34.82*(x[0]*x[6]) + 70.89*(x[1]*x[1]) + 43.16*(x[1]*x[2])
        + 30.82*(x[1]*x[3]) + 46.48*(x[1]*x[4]) + 47.6*(x[1]*x[5]) + 25.24*(x[1]*x[6]) + 25.51*(x[2]*x[2])
        + 19.2*(x[2]*x[3]) + 45.26*(x[2]*x[4]) + 26.44*(x[2]*x[5]) + 9.4*(x[2]*x[6]) + 22.33*(x[3]*x[3])
        + 20.64*(x[3]*x[4]) + 20.92*(x[3]*x[5]) + 2*(x[3]*x[6]) + 30.01*(x[4]*x[4]) + 32.72*(x[4]*x[5])
        + 14.4*(x[4]*x[6]) + 42.23*(x[5]*x[5]) + 19.8*(x[5]*x[6]) + 16.42*(x[6]*x[6]) - 0.06435*x[0]
        - 0.0548*x[1] - 0.02505*x[2] - 0.0762*x[3] - 0.03815*x[4] - 0.0927*x[5] - 0.031*x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
