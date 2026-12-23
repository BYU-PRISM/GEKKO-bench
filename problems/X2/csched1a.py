"""csched1a

Set:          X2, MINLPLib
Application:  Cyclic Scheduling of Continuous Parallel Units
Type:         MINLP, minimize
Solver size:  38 variables (15 integer), 22 equations, 10 slacks
Model:        28 variables, 22 constraints (12 equalities), 70 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; functions: exp division
Reference:    -30430.17682, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       csched1a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(1, lb=0.01, ub=4) for _ in range(3)]
    x.append(m.Var(100, lb=0))
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    m.Equation(350*x[6] - 1300*x[0] + x[7] == 0)
    m.Equation(300*x[6] - 1000*x[1] + x[8] == 0)
    m.Equation(300*x[6] - 1100*x[2] + x[9] == 0)
    m.Equation(x[7] - 300*x[6] <= 0)
    m.Equation(x[8] - 300*x[6] <= 0)
    m.Equation(x[9] - 300*x[6] <= 0)
    m.Equation(x[3] - 0.01*x[13] - x[14] - 2*x[15] - 3*x[16] - 4*x[17] == 0)
    m.Equation(x[4] - 0.01*x[18] - x[19] - 2*x[20] - 3*x[21] - 4*x[22] == 0)
    m.Equation(x[5] - 0.01*x[23] - x[24] - 2*x[25] - 3*x[26] - 4*x[27] == 0)
    m.Equation(-x[13] - x[14] - x[15] - x[16] - x[17] == -1)
    m.Equation(-x[18] - x[19] - x[20] - x[21] - x[22] == -1)
    m.Equation(-x[23] - x[24] - x[25] - x[26] - x[27] == -1)
    m.Equation(x[10] - x[0] - 2*x[3] == 0)
    m.Equation(x[11] - x[1] - 3*x[4] == 0)
    m.Equation(x[12] - x[2] - 3*x[5] == 0)
    m.Equation(x[10] - x[6] + x[11] + x[12] <= 0)
    m.Equation(x[0] + 150*x[13] <= 150)
    m.Equation(x[1] + 150*x[18] <= 150)
    m.Equation(x[2] + 150*x[23] <= 150)
    m.Equation(x[3] >= 1)
    m.Equation(x[4] >= 1)
    m.Equation(x[5] >= 1)
    m.Minimize(-(((416000 - 416000*m.exp(-(0.1*x[0]/x[3])))*x[3] + 37440*x[0] - 100*x[3]
        + (124615.384615385 - 124615.384615385*m.exp(-(0.13*x[1]/x[4])))*x[4] + 9000*x[1] - 90*x[4]
        + (278666.666666667 - 278666.666666667*m.exp(-(0.09*x[2]/x[5])))*x[5] + 15840*x[2] - 80*x[5])/x[6]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
