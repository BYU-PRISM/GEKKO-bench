"""flay04m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  78 variables (24 integer), 42 equations, 36 slacks
Model:        42 variables, 42 constraints (6 equalities), 150 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    54.40588203, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       flay04m.nl
Also in:      X3/flay04m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(3, lb=3, ub=13.3333333333333))
    x.append(m.Var(3, lb=3, ub=16.6666666666667))
    x.append(m.Var(3, lb=3, ub=20))
    x.append(m.Var(3, lb=3, ub=11.6666666666667))
    x += [m.Var(0, lb=0, ub=97) for _ in range(8)]
    x.append(m.Var(3, lb=3, ub=13.3333333333333))
    x.append(m.Var(3, lb=3, ub=16.6666666666667))
    x.append(m.Var(3, lb=3, ub=20))
    x.append(m.Var(3, lb=3, ub=11.6666666666667))
    x += [m.Var(0, lb=0, ub=100) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    m.Equation(40/x[0] - x[12] <= 0)
    m.Equation(50/x[1] - x[13] <= 0)
    m.Equation(60/x[2] - x[14] <= 0)
    m.Equation(35/x[3] - x[15] <= 0)
    m.Equation(x[16] - x[4] - x[12] >= 0)
    m.Equation(x[16] - x[5] - x[13] >= 0)
    m.Equation(x[16] - x[6] - x[14] >= 0)
    m.Equation(x[16] - x[7] - x[15] >= 0)
    m.Equation(x[17] - x[0] - x[8] >= 0)
    m.Equation(x[17] - x[1] - x[9] >= 0)
    m.Equation(x[17] - x[2] - x[10] >= 0)
    m.Equation(x[17] - x[3] - x[11] >= 0)
    m.Equation(x[4] - x[5] + x[12] + 110.333333333333*x[18] <= 110.333333333333)
    m.Equation(x[4] - x[6] + x[12] + 110.333333333333*x[19] <= 110.333333333333)
    m.Equation(x[4] - x[7] + x[12] + 110.333333333333*x[20] <= 110.333333333333)
    m.Equation(x[5] - x[6] + x[13] + 113.666666666667*x[21] <= 113.666666666667)
    m.Equation(x[5] - x[7] + x[13] + 113.666666666667*x[22] <= 113.666666666667)
    m.Equation(x[6] - x[7] + x[14] + 117*x[23] <= 117)
    m.Equation(x[5] - x[4] + x[13] + 113.666666666667*x[24] <= 113.666666666667)
    m.Equation(x[6] - x[4] + x[14] + 117*x[25] <= 117)
    m.Equation(x[7] - x[4] + x[15] + 108.666666666667*x[26] <= 108.666666666667)
    m.Equation(x[6] - x[5] + x[14] + 117*x[27] <= 117)
    m.Equation(x[7] - x[5] + x[15] + 108.666666666667*x[28] <= 108.666666666667)
    m.Equation(x[7] - x[6] + x[15] + 108.666666666667*x[29] <= 108.666666666667)
    m.Equation(x[0] + x[8] - x[9] + 110.333333333333*x[30] <= 110.333333333333)
    m.Equation(x[0] + x[8] - x[10] + 110.333333333333*x[31] <= 110.333333333333)
    m.Equation(x[0] + x[8] - x[11] + 110.333333333333*x[32] <= 110.333333333333)
    m.Equation(x[1] + x[9] - x[10] + 113.666666666667*x[33] <= 113.666666666667)
    m.Equation(x[1] + x[9] - x[11] + 113.666666666667*x[34] <= 113.666666666667)
    m.Equation(x[2] + x[10] - x[11] + 117*x[35] <= 117)
    m.Equation(x[1] - x[8] + x[9] + 113.666666666667*x[36] <= 113.666666666667)
    m.Equation(x[2] - x[8] + x[10] + 117*x[37] <= 117)
    m.Equation(x[3] - x[8] + x[11] + 108.666666666667*x[38] <= 108.666666666667)
    m.Equation(x[2] - x[9] + x[10] + 117*x[39] <= 117)
    m.Equation(x[3] - x[9] + x[11] + 108.666666666667*x[40] <= 108.666666666667)
    m.Equation(x[3] - x[10] + x[11] + 108.666666666667*x[41] <= 108.666666666667)
    m.Equation(x[18] + x[24] + x[30] + x[36] == 1)
    m.Equation(x[19] + x[25] + x[31] + x[37] == 1)
    m.Equation(x[20] + x[26] + x[32] + x[38] == 1)
    m.Equation(x[21] + x[27] + x[33] + x[39] == 1)
    m.Equation(x[22] + x[28] + x[34] + x[40] == 1)
    m.Equation(x[23] + x[29] + x[35] + x[41] == 1)
    m.Minimize(2*x[16] + 2*x[17])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
