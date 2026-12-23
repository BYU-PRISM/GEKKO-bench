"""issue-3170

Set:          M5, HiGHS and SCIP regression instances
Application:  regression case kept by the HiGHS or SCIP developers
Type:         MILP, minimize
Solver size:  69 variables (10 integer), 39 equations, 39 slacks
Model:        30 variables, 39 constraints (0 equalities), 167 linear or quadratic nonzeros
Features:     mixed binary; inequality constraints only
Reference:    -21446579.3647, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       issue-3170.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=1000))
    x += [m.Var(0, lb=0, ub=200) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=100) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1000))
    x.append(m.Var(0, lb=0, ub=20))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(0, lb=0, ub=500) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=20) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=20))
    m.Equation(20*x[7] - 20*x[3] + 10*x[10] - 32*x[11] <= 1)
    m.Equation(32*x[4] + 10*x[5] + 128*x[11] - 32*x[12] <= 1)
    m.Equation(32*x[0] + 4*x[1] + 32*x[4] + x[12] - 100*x[13] <= 0)
    m.Equation(16*x[3] + 3*x[9] + 0.5*x[13] - x[14] <= 9)
    m.Equation(1.5*x[3] - 2*x[0] + 64*x[9] + 64*x[14] - 5*x[15] <= 12)
    m.Equation(32*x[6] - x[3] + x[7] + 128*x[15] - 64*x[16] <= 12)
    m.Equation(2*x[4] + 32*x[8] + 4*x[16] - 3*x[17] <= 12)
    m.Equation(2.5*x[1] - 128*x[4] + 0.5*x[8] + 4*x[17] - x[18] <= 12)
    m.Equation(128*x[18] - 10*x[2] - 32*x[4] - 0.5*x[5] - 128*x[19] <= 1)
    m.Equation(20*x[7] + 8*x[19] - 10*x[20] <= 9)
    m.Equation(20*x[20] - 64*x[5] - x[21] <= 9)
    m.Equation(2*x[2] + 20*x[9] + 2*x[21] - 32*x[22] <= 1)
    m.Equation(1.5*x[7] - 32*x[8] + 128*x[22] - 50*x[23] <= 0)
    m.Equation(3*x[23] - 98*x[5] - 20*x[6] - 4*x[24] <= 9)
    m.Equation(8*x[7] - 3*x[3] + 32*x[24] - 50*x[25] <= 9)
    m.Equation(32*x[25] - 2*x[4] - 4*x[26] <= 20)
    m.Equation(5*x[26] - 10*x[3] - 2*x[27] <= 12)
    m.Equation(2*x[2] - 2.5*x[0] + 100*x[6] + 4*x[27] - 64*x[28] <= 9)
    m.Equation(2*x[7] + 5*x[28] - 20*x[29] <= 20)
    m.Equation(x[25] - 200*x[0] <= 10)
    m.Equation(x[25] - 128*x[0] <= 2)
    m.Equation(2*x[0] + x[1] + x[8] <= 1)
    m.Equation(2*x[1] + x[4] <= 1)
    m.Equation(x[0] + x[1] + x[6] <= 1)
    m.Equation(x[0] + x[7] + x[9] <= 1)
    m.Equation(x[29] - 30*x[1] <= 4)
    m.Equation(50*x[9] - 16*x[22] - 64*x[24] + 2.5*x[25] <= 33)
    m.Equation(100*x[3] - 16*x[4] + 3*x[19] - 32*x[26] <= 0)
    m.Equation(2*x[3] + x[8] - 4*x[17] + 5*x[19] <= 20)
    m.Equation(78*x[5] + 80*x[8] <= 20)
    m.Equation(64*x[24] - 2.5*x[0] - x[8] - 3*x[13] <= 9)
    m.Equation(-(1.5*x[9]) - 100*x[14] <= 0)
    m.Equation(64*x[6] + 128*x[7] - 2.5*x[15] - 3*x[23] <= 12)
    m.Equation(1.5*x[17] + 2.5*x[19] - 2.5*x[23] <= 2)
    m.Equation(101*x[7] + 100*x[22] <= 2)
    m.Equation(0.5*x[2] - 1.5*x[6] - 5*x[11] + 3*x[12] <= 5)
    m.Equation(16*x[28] - 50*x[18] <= 5)
    m.Equation(x[14] - 128*x[17] + 100*x[25] <= 1)
    m.Equation(-(32*x[3]) - 2*x[7] - 5*x[13] - 10*x[14] - 0.5*x[27] <= 20)
    m.Minimize(-(2.5*x[0]) - 2.5*x[1] - 10000*x[2] - 5*x[3] - 1e-06*x[4] - 0.5*x[5] - 0.5*x[6] - 1e-06*x[7] - 5*x[8]
        - 5*x[9] - 1000000*x[10] - 10000*x[11] - 100*x[12] - 1000000*x[13] - 10*x[14] - x[15] - x[16]
        - 1e-06*x[17] - 100*x[18] - 10*x[19] - 1e-06*x[20] - 0.5*x[21] - 0.5*x[22] - 100*x[23] - 5*x[24]
        - x[25] - 0.25*x[26] - 5*x[27] - 10*x[28] - 2.5*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
