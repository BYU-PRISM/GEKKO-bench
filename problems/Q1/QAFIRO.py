"""QAFIRO

Set:          Q1, Maros-Meszaros convex QP
Application:  Netlib LP with an added convex quadratic objective
Type:         QP, minimize
Solver size:  51 variables (0 integer), 27 equations, 19 slacks
Model:        32 variables, 27 constraints (8 equalities), 100 linear or quadratic nonzeros
Features:     convex
Reference:    -1.59078179389, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       QAFIRO.QPS
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(32)]
    m.Equation(x[1] - x[0] + x[2] == 0)
    m.Equation(x[3] - 1.06*x[0] == 0)
    m.Equation(x[0] <= 80)
    m.Equation(1.4*x[12] - x[1] <= 0)
    m.Equation(x[12] - x[4] - x[5] - x[6] - x[7] + x[13] == 0)
    m.Equation(x[14] - 1.06*x[4] - 1.06*x[5] - 0.96*x[6] - 0.86*x[7] == 0)
    m.Equation(x[4] - x[8] <= 80)
    m.Equation(x[5] - x[9] <= 0)
    m.Equation(x[6] - x[10] <= 0)
    m.Equation(x[7] - x[11] <= 0)
    m.Equation(x[16] - x[15] + x[17] + x[18] == 0)
    m.Equation(x[19] - 0.43*x[15] == 0)
    m.Equation(x[15] <= 500)
    m.Equation(1.4*x[28] - x[16] <= 0)
    m.Equation(x[30] - 0.43*x[20] - 0.43*x[21] - 0.39*x[22] - 0.37*x[23] == 0)
    m.Equation(x[20] + x[21] + x[22] + x[23] - x[28] + x[29] + x[31] == 44)
    m.Equation(x[20] - x[24] <= 500)
    m.Equation(x[21] - x[25] <= 0)
    m.Equation(x[22] - x[26] <= 0)
    m.Equation(x[23] - x[27] <= 0)
    m.Equation(2.364*x[8] + 2.386*x[9] + 2.408*x[10] + 2.429*x[11] - x[18] + 2.191*x[24] + 2.219*x[25] + 2.249*x[26]
        + 2.279*x[27] <= 0)
    m.Equation(0.109*x[15] - x[2] <= 0)
    m.Equation(0.109*x[20] - x[13] + 0.108*x[21] + 0.108*x[22] + 0.107*x[23] <= 0)
    m.Equation(0.301*x[0] - x[17] <= 0)
    m.Equation(0.301*x[4] + 0.313*x[5] + 0.313*x[6] + 0.326*x[7] - x[29] <= 0)
    m.Equation(x[3] + x[19] <= 310)
    m.Equation(x[14] + x[30] <= 300)
    m.Minimize(10*x[31] - 0.4*x[1] - 0.32*x[12] - 0.6*x[16] - 0.48*x[28] + 5*x[0]**2 + x[0]*x[1] + x[0]*x[2]
        + 5*x[1]**2 + x[1]*x[2] + 5*x[2]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
