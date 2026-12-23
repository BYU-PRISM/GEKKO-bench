"""enlight4

Set:          M3, MIPLIB 2017 collection, easy part
Application:  Lights Out puzzle
Type:         MILP, minimize
Solver size:  32 variables (32 integer), 16 equations, 0 slacks
Model:        32 variables, 16 constraints (16 equalities), 96 linear or quadratic nonzeros
Features:     infeasible; pure binary and integer; equality constraints only
Reference:    infeasible (MIPLIB 2017 .solu file)
Checked:      model equals the source; infeasible, as the source
Source:       enlight4.mps.gz
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    x += [m.Var(0, lb=0, integer=integer) for _ in range(16)]
    m.Equation(x[1] + x[4] + x[5] + x[6] + x[9] - 2*x[16] == 0)
    m.Equation(x[2] + x[5] + x[6] + x[7] + x[10] - 2*x[17] == 0)
    m.Equation(x[5] + x[8] + x[9] + x[10] + x[13] - 2*x[18] == 0)
    m.Equation(x[6] + x[9] + x[10] + x[11] + x[14] - 2*x[19] == 0)
    m.Equation(x[0] + x[1] + x[2] + x[5] - 2*x[20] == 0)
    m.Equation(x[1] + x[2] + x[3] + x[6] - 2*x[21] == 0)
    m.Equation(x[9] + x[12] + x[13] + x[14] - 2*x[22] == 0)
    m.Equation(x[10] + x[13] + x[14] + x[15] - 2*x[23] == 0)
    m.Equation(x[0] + x[4] + x[5] + x[8] - 2*x[24] == 0)
    m.Equation(x[4] + x[8] + x[9] + x[12] - 2*x[25] == 0)
    m.Equation(x[3] + x[6] + x[7] + x[11] - 2*x[26] == 0)
    m.Equation(x[7] + x[10] + x[11] + x[15] - 2*x[27] == 0)
    m.Equation(x[0] + x[1] + x[4] - 2*x[28] == -1)
    m.Equation(x[8] + x[12] + x[13] - 2*x[29] == 0)
    m.Equation(x[2] + x[3] + x[7] - 2*x[30] == 0)
    m.Equation(x[11] + x[14] + x[15] - 2*x[31] == 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
