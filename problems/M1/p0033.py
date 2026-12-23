"""p0033

Set:          M1, MIPLIB 3
Application:  pure 0-1 program from practice
Type:         MILP, minimize
Solver size:  48 variables (33 integer), 15 equations, 15 slacks
Model:        33 variables, 15 constraints (0 equalities), 131 linear or quadratic nonzeros
Features:     pure binary; inequality constraints only
Reference:    3089.0, optimal (MIPLIB 3 catalogue)
Checked:      model equals the source; same answer
Source:       p0033.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(33)]
    m.Equation(x[0] + x[1] + x[2] + x[3] <= 1)
    m.Equation(x[4] + x[5] + x[6] <= 1)
    m.Equation(x[7] + x[8] <= 1)
    m.Equation(x[9] + x[10] + x[11] + x[12] + x[14] <= 1)
    m.Equation(-(230*x[9]) - 200*x[15] - 400*x[16] <= -5)
    m.Equation(300*x[2] + 300*x[3] + 285*x[4] + 285*x[5] + 265*x[7] + 265*x[8] + 230*x[11] + 230*x[12] + 190*x[13]
        + 200*x[21] + 400*x[22] + 200*x[23] + 400*x[24] + 200*x[25] + 400*x[26] + 200*x[27] + 400*x[28]
        + 200*x[29] + 400*x[30] <= 2700)
    m.Equation(-(300*x[2]) - 300*x[3] - 285*x[4] - 285*x[5] - 265*x[7] - 265*x[8] - 230*x[11] - 230*x[12] - 190*x[13]
        - 200*x[21] - 400*x[22] - 200*x[23] - 400*x[24] - 200*x[25] - 400*x[26] - 200*x[27] - 400*x[28]
        - 200*x[29] - 400*x[30] <= -2600)
    m.Equation(-(300*x[3]) - 200*x[29] - 400*x[30] <= -100)
    m.Equation(-(300*x[0]) - 285*x[5] - 265*x[8] - 190*x[13] - 200*x[25] - 400*x[26] <= -900)
    m.Equation(-(300*x[0]) - 300*x[2] - 285*x[5] - 265*x[8] - 230*x[12] - 190*x[13] - 200*x[25] - 400*x[26]
        - 200*x[27] - 400*x[28] <= -1656)
    m.Equation(-(285*x[4]) - 265*x[7] - 230*x[10] - 200*x[21] - 400*x[22] <= -335)
    m.Equation(-(285*x[4]) - 265*x[7] - 230*x[10] - 230*x[11] - 200*x[21] - 400*x[22] - 200*x[23] - 400*x[24] <= -1026)
    m.Equation(-(300*x[1]) - 200*x[17] - 400*x[18] <= -5)
    m.Equation(-(300*x[1]) - 200*x[17] - 400*x[18] - 200*x[19] - 400*x[20] <= -500)
    m.Equation(-(285*x[6]) - 200*x[31] - 400*x[32] <= -270)
    m.Minimize(171*x[0] + 171*x[1] + 171*x[2] + 171*x[3] + 163*x[4] + 162*x[5] + 163*x[6] + 69*x[7] + 69*x[8]
        + 183*x[9] + 183*x[10] + 183*x[11] + 183*x[12] + 49*x[13] + 183*x[14] + 258*x[15] + 517*x[16]
        + 250*x[17] + 500*x[18] + 250*x[19] + 500*x[20] + 159*x[21] + 318*x[22] + 159*x[23] + 318*x[24]
        + 159*x[25] + 318*x[26] + 159*x[27] + 318*x[28] + 114*x[29] + 228*x[30] + 159*x[31] + 318*x[32])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
