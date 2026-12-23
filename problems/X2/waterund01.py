"""waterund01

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  58 variables (0 integer), 38 equations, 18 slacks
Model:        40 variables, 38 constraints (20 equalities), 74 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    86.83333333, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       waterund01.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=100000) for _ in range(40)]
    m.Equation(x[0]*x[15] - 250*x[36] - x[3]*x[21] - x[7]*x[23] - x[11]*x[25] == 0)
    m.Equation(x[0]*x[16] - 100*x[36] - x[3]*x[22] - x[7]*x[24] - x[11]*x[26] == 0)
    m.Equation(x[1]*x[17] - 250*x[37] - x[4]*x[21] - x[8]*x[23] - x[12]*x[25] == 0)
    m.Equation(x[1]*x[18] - 100*x[37] - x[4]*x[22] - x[8]*x[24] - x[12]*x[26] == 0)
    m.Equation(x[2]*x[19] - 250*x[38] - x[5]*x[21] - x[9]*x[23] - x[13]*x[25] == 0)
    m.Equation(x[2]*x[20] - 100*x[38] - x[5]*x[22] - x[9]*x[24] - x[13]*x[26] == 0)
    m.Equation(-(x[0]*(x[21] - x[15])) == -690)
    m.Equation(-(x[0]*(x[22] - x[16])) == -1380)
    m.Equation(-(x[1]*(x[23] - x[17])) == -2350)
    m.Equation(-(x[1]*(x[24] - x[18])) == -2820)
    m.Equation(-(x[2]*(x[25] - x[19])) == -6150)
    m.Equation(-(x[2]*(x[26] - x[20])) == -18450)
    m.Equation(-(250*x[39]) - x[6]*x[21] - x[10]*x[23] - x[14]*x[25] >= -14000)
    m.Equation(-(100*x[39]) - x[6]*x[22] - x[10]*x[24] - x[14]*x[26] >= -5600)
    m.Equation(x[0] - x[3] - x[7] - x[11] - x[27] - x[36] == 0)
    m.Equation(x[1] - x[4] - x[8] - x[12] - x[28] - x[37] == 0)
    m.Equation(x[2] - x[5] - x[9] - x[13] - x[29] - x[38] == 0)
    m.Equation(-x[6] - x[10] - x[14] - x[30] - x[39] == -70)
    m.Equation(x[0] - x[3] - x[4] - x[5] - x[6] - x[32] == 0)
    m.Equation(x[1] - x[7] - x[8] - x[9] - x[10] - x[33] == 0)
    m.Equation(x[2] - x[11] - x[12] - x[13] - x[14] - x[34] == 0)
    m.Equation(-x[35] - x[36] - x[37] - x[38] - x[39] == -60)
    m.Equation(x[15] <= 20)
    m.Equation(x[16] <= 60)
    m.Equation(x[17] <= 50)
    m.Equation(x[18] <= 20)
    m.Equation(x[19] <= 100)
    m.Equation(x[20] <= 150)
    m.Equation(x[21] <= 50)
    m.Equation(x[22] <= 120)
    m.Equation(x[23] <= 100)
    m.Equation(x[24] <= 80)
    m.Equation(x[25] <= 150)
    m.Equation(x[26] <= 300)
    m.Equation(x[0] <= 23)
    m.Equation(x[1] <= 47)
    m.Equation(x[2] <= 123)
    m.Equation(x[31] <= 0)
    m.Minimize(x[27] + x[28] + x[29] + x[30])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
