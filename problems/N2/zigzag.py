"""zigzag

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear optimal control problem with both state- and control constraints
Type:         NLP, minimize
Solver size:  68 variables (0 integer), 50 equations, 0 slacks
Model:        58 variables, 50 constraints (50 equalities), 130 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; nonlinear constraints; functions:
              trigonometric; two-sided rows; fixed variables
Reference:    1.799999067, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       zigzag.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=0, ub=10))
    x.append(m.Var(2, lb=0, ub=10))
    x.append(m.Var(3, lb=0, ub=10))
    x.append(m.Var(4, lb=0, ub=10))
    x.append(m.Var(5, lb=0, ub=10))
    x.append(m.Var(6, lb=0, ub=10))
    x.append(m.Var(7, lb=0, ub=10))
    x.append(m.Var(8, lb=0, ub=10))
    x.append(m.Var(9, lb=0, ub=10))
    x.append(m.Var(10, lb=0, ub=10))
    x += [m.Param(0) for _ in range(4)]
    x.append(m.Var(0))
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(2)]
    x += [m.Param(0) for _ in range(2)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(20)]
    r0 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r0 == x[14] - m.sin(x[0]))
    r1 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r1 == x[17] - m.sin(x[1]))
    r2 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r2 == x[20] - m.sin(x[2]))
    r3 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r3 == x[23] - m.sin(x[3]))
    r4 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r4 == x[26] - m.sin(x[4]))
    r5 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r5 == x[29] - m.sin(x[5]))
    r6 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r6 == x[32] - m.sin(x[6]))
    r7 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r7 == x[35] - m.sin(x[7]))
    r8 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r8 == x[38] - m.sin(x[8]))
    r9 = m.Var(0, lb=-0.1, ub=0.1)
    m.Equation(r9 == x[41] - m.sin(x[9]))
    m.Equation(0.5*x[15] - 0.5*x[12] - x[44] == 0)
    m.Equation(0.5*x[16] - 0.5*x[13] - x[45] == 0)
    m.Equation(x[0] - x[10] - x[15] == 0)
    m.Equation(x[14] - x[11] - x[16] == 0)
    m.Equation(0.5*x[18] - 0.5*x[15] - x[46] == 0)
    m.Equation(0.5*x[19] - 0.5*x[16] - x[47] == 0)
    m.Equation(x[1] - x[0] - x[18] == 0)
    m.Equation(x[17] - x[14] - x[19] == 0)
    m.Equation(0.5*x[21] - 0.5*x[18] - x[48] == 0)
    m.Equation(0.5*x[22] - 0.5*x[19] - x[49] == 0)
    m.Equation(x[2] - x[1] - x[21] == 0)
    m.Equation(x[20] - x[17] - x[22] == 0)
    m.Equation(0.5*x[24] - 0.5*x[21] - x[50] == 0)
    m.Equation(0.5*x[25] - 0.5*x[22] - x[51] == 0)
    m.Equation(x[3] - x[2] - x[24] == 0)
    m.Equation(x[23] - x[20] - x[25] == 0)
    m.Equation(0.5*x[27] - 0.5*x[24] - x[52] == 0)
    m.Equation(0.5*x[28] - 0.5*x[25] - x[53] == 0)
    m.Equation(x[4] - x[3] - x[27] == 0)
    m.Equation(x[26] - x[23] - x[28] == 0)
    m.Equation(0.5*x[30] - 0.5*x[27] - x[54] == 0)
    m.Equation(0.5*x[31] - 0.5*x[28] - x[55] == 0)
    m.Equation(x[5] - x[4] - x[30] == 0)
    m.Equation(x[29] - x[26] - x[31] == 0)
    m.Equation(0.5*x[33] - 0.5*x[30] - x[56] == 0)
    m.Equation(0.5*x[34] - 0.5*x[31] - x[57] == 0)
    m.Equation(x[6] - x[5] - x[33] == 0)
    m.Equation(x[32] - x[29] - x[34] == 0)
    m.Equation(0.5*x[36] - 0.5*x[33] - x[58] == 0)
    m.Equation(0.5*x[37] - 0.5*x[34] - x[59] == 0)
    m.Equation(x[7] - x[6] - x[36] == 0)
    m.Equation(x[35] - x[32] - x[37] == 0)
    m.Equation(0.5*x[39] - 0.5*x[36] - x[60] == 0)
    m.Equation(0.5*x[40] - 0.5*x[37] - x[61] == 0)
    m.Equation(x[8] - x[7] - x[39] == 0)
    m.Equation(x[38] - x[35] - x[40] == 0)
    m.Equation(0.5*x[42] - 0.5*x[39] - x[62] == 0)
    m.Equation(0.5*x[43] - 0.5*x[40] - x[63] == 0)
    m.Equation(x[9] - x[8] - x[42] == 0)
    m.Equation(x[41] - x[38] - x[43] == 0)
    m.Minimize(0.01818181818181818*((x[0] - 10)*(x[0] - 10)) + 0.03636363636363636*((x[1] - 10)*(x[1] - 10))
        + 0.05454545454545455*((x[2] - 10)*(x[2] - 10)) + 0.07272727272727272*((x[3] - 10)*(x[3] - 10))
        + 0.09090909090909091*((x[4] - 10)*(x[4] - 10)) + 0.1090909090909091*((x[5] - 10)*(x[5] - 10))
        + 0.1272727272727273*((x[6] - 10)*(x[6] - 10)) + 0.14545454545454545*((x[7] - 10)*(x[7] - 10))
        + 0.16363636363636364*((x[8] - 10)*(x[8] - 10)) + 0.18181818181818182*((x[9] - 10)*(x[9] - 10)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
