"""infeasible-mip1

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  54 variables (11 integer), 38 equations, 32 slacks
Model:        22 variables, 38 constraints (6 equalities), 287 linear or quadratic nonzeros
Features:     infeasible; mixed binary
Reference:    infeasible (HiGHS on the source file)
Checked:      model equals the source; infeasible, as the source
Source:       infeasible-mip1.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(11)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(x[0] + x[1] + x[2] + x[6] == 350)
    m.Equation(x[3] + x[4] + x[5] + x[7] == 600)
    m.Equation(x[0] + x[3] - x[8] == 325)
    m.Equation(x[1] + x[4] - x[9] == 300)
    m.Equation(x[2] + x[5] - x[10] == 275)
    m.Equation(-x[11] - x[12] - x[13] - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] == -5)
    m.Equation(x[0] - 325*x[11] <= 0)
    m.Equation(x[1] - 300*x[12] <= 0)
    m.Equation(x[2] - 275*x[13] <= 0)
    m.Equation(x[3] - 325*x[14] <= 0)
    m.Equation(x[4] - 300*x[15] <= 0)
    m.Equation(x[5] - 275*x[16] <= 0)
    m.Equation(x[6] - 350*x[17] <= 0)
    m.Equation(x[7] - 600*x[18] <= 0)
    m.Equation(x[8] - 325*x[19] <= 0)
    m.Equation(x[9] - 300*x[20] <= 0)
    m.Equation(x[10] - 275*x[21] <= 0)
    m.Equation(x[11] - x[12] + x[13] - x[14] - x[15] - x[16] - x[17] + x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[13] - x[11] - x[12] - x[14] + x[15] - x[16] - x[17] + x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] + x[13] - x[14] + x[15] - x[16] - x[17] + x[18] - x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] + x[13] - x[14] + x[15] - x[16] - x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] + x[13] - x[14] + x[15] - x[16] - x[17] + x[18] + x[19] - x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] + x[13] - x[14] + x[15] - x[16] - x[17] + x[18] + x[19] + x[20] - x[21] >= -4)
    m.Equation(x[11] - x[12] - x[13] - x[14] + x[15] - x[16] - x[17] + x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[13] - x[11] - x[12] - x[14] + x[15] - x[16] + x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] - x[13] - x[14] + x[15] - x[16] + x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[13] - x[11] - x[12] + x[14] - x[15] - x[16] + x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[12] - x[11] + x[13] + x[14] - x[15] - x[16] - x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[12] - x[11] + x[13] - x[14] - x[15] - x[16] - x[17] + x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[12] - x[11] - x[13] + x[14] - x[15] - x[16] + x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] - x[13] - x[14] + x[15] - x[16] + x[17] + x[18] + x[19] + x[20] - x[21] >= -4)
    m.Equation(x[13] - x[11] - x[12] - x[14] + x[15] - x[16] + x[17] + x[18] - x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] - x[13] - x[14] - x[15] + x[16] + x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] - x[13] - x[14] - x[15] + x[16] - x[17] + x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[12] - x[11] - x[13] - x[14] - x[15] + x[16] - x[17] + x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[12] - x[11] - x[13] - x[14] - x[15] + x[16] + x[17] - x[18] + x[19] + x[20] + x[21] >= -4)
    m.Equation(x[11] - x[12] - x[13] - x[14] - x[15] + x[16] + x[17] + x[18] + x[19] - x[20] + x[21] >= -4)
    m.Equation(x[12] - x[11] - x[13] - x[14] - x[15] + x[16] + x[17] + x[18] - x[19] + x[20] + x[21] >= -4)
    m.Minimize(0.225*x[0] + 0.153*x[1] + 0.162*x[2] + 0.225*x[3] + 0.162*x[4] + 0.126*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
