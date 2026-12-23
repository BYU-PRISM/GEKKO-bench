"""disc2

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The problem is to find the minimum disc radius subject to polygon determined by boundary discs
              intersecting all interior discs
Type:         NLP, minimize
Solver size:  34 variables (0 integer), 23 equations, 6 slacks
Model:        28 variables, 23 constraints (17 equalities), 25 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    1.56249993377, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       disc2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=3))
    x += [m.Var(0) for _ in range(22)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(5)]
    m.Equation(x[1]**2 + (x[2] - 10)**2 - x[0]**2 == 0)
    m.Equation((x[3] - 8)**2 + (x[4] - 10)**2 - x[0]**2 == 0)
    m.Equation((x[5] - 12)**2 + (x[6] - 5)**2 - x[0]**2 == 0)
    m.Equation((x[7] - 8)**2 + x[8]**2 - x[0]**2 == 0)
    m.Equation(x[9]**2 + x[10]**2 - x[0]**2 == 0)
    m.Equation(x[0]**2 - (x[11] - 4)**2 - (x[12] - 8)**2 >= 0)
    m.Equation(x[0]**2 - (x[13] - 8)**2 - (x[14] - 7)**2 >= 0)
    m.Equation(x[0]**2 - (x[15] - 8)**2 - (x[16] - 3)**2 >= 0)
    m.Equation(x[0]**2 - (x[17] - 4)**2 - (x[18] - 1)**2 >= 0)
    m.Equation(x[0]**2 - (x[19] - 2)**2 - (x[20] - 3)**2 >= 0)
    m.Equation(x[0]**2 - (x[21] - 2)**2 - (x[22] - 6)**2 >= 0)
    m.Equation(x[11] - x[1] - (x[3] - x[1])*x[23] == 0)
    m.Equation(x[12] - x[2] - (x[4] - x[2])*x[23] == 0)
    m.Equation(x[13] - x[3] - (x[5] - x[3])*x[24] == 0)
    m.Equation(x[14] - x[4] - (x[6] - x[4])*x[24] == 0)
    m.Equation(x[15] - x[5] - (x[7] - x[5])*x[25] == 0)
    m.Equation(x[16] - x[6] - (x[8] - x[6])*x[25] == 0)
    m.Equation(x[17] - x[7] - (x[9] - x[7])*x[26] == 0)
    m.Equation(x[18] - x[8] - (x[10] - x[8])*x[26] == 0)
    m.Equation(x[19] - x[9] - (x[1] - x[9])*x[27] == 0)
    m.Equation(x[20] - x[10] - (x[2] - x[10])*x[27] == 0)
    m.Equation(x[21] - x[9] - (x[1] - x[9])*x[27] == 0)
    m.Equation(x[22] - x[10] - (x[2] - x[10])*x[27] == 0)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
