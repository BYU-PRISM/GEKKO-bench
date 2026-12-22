"""bgprtr

Set:          L2, Netlib infeasible LP
Application:  infeasible LP collected by J. Chinneck
Type:         LP, minimize
Solver size:  40 variables (0 integer), 20 equations, 6 slacks
Model:        34 variables, 20 constraints (14 equalities), 90 linear or quadratic nonzeros
Features:     infeasible
Reference:    infeasible (Netlib infeasible LP collection)
Checked:      model equals the source; infeasible, as the source
Source:       bgprtr.mps
Also in:      L5/infeas-bgprtr
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(34)]
    m.Equation(x[0] + x[2] - x[16] == 130)
    m.Equation(x[1] + x[3] - x[17] == 190)
    m.Equation(900*x[26] + 90*x[27] <= 8)
    m.Equation(900*x[28] + 90*x[29] <= 80000)
    m.Equation(600*x[30] + 60*x[31] <= 70000)
    m.Equation(600*x[32] + 60*x[33] <= 70000)
    m.Equation(x[4] + x[6] <= 1000)
    m.Equation(x[5] + x[7] <= 1000)
    m.Equation(6*x[26] - x[4] - x[8] == 0)
    m.Equation(6*x[30] - x[6] - x[10] == 0)
    m.Equation(6*x[28] - x[5] - x[9] == 0)
    m.Equation(6*x[32] - x[7] - x[11] == 0)
    m.Equation(x[0] + x[22] - x[26] == 5)
    m.Equation(x[1] - x[22] + x[23] - x[28] == 0)
    m.Equation(x[2] + x[24] - x[30] == 2)
    m.Equation(x[3] - x[24] + x[25] - x[32] == 0)
    m.Equation(x[12] + x[18] + x[26] - x[27] == 6)
    m.Equation(x[13] - x[14] - x[18] + x[19] + x[28] - x[29] == 0)
    m.Equation(x[14] + x[20] + x[30] - x[31] == 4)
    m.Equation(x[15] - x[12] - x[20] + x[21] + x[32] - x[33] == 0)
    m.Minimize(29970*x[0] + 29970*x[1] + 29910*x[2] + 29910*x[3] - 1000*x[4] - 1000*x[5] - 1000*x[6] - 1000*x[7]
        - 1200*x[8] - 1200*x[9] - 1200*x[10] - 1200*x[11] - 20*x[12] - 20*x[13] - 20*x[14] - 20*x[15]
        - 3000*x[16] - 3000*x[17] - 20*x[18] - 20*x[19] - 20*x[20] - 20*x[21] - 300*x[22] - 300*x[23]
        - 300*x[24] - 300*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
