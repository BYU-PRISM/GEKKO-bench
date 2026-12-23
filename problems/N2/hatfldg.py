"""hatfldg

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  test problem from the OPTIMA user manual
Type:         NLP, minimize
Solver size:  25 variables (0 integer), 25 equations, 0 slacks
Model:        25 variables, 25 constraints (25 equalities), 48 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hatfldg.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(25)]
    m.Equation(x[1] - x[12] + x[1]*(x[0] - x[2]) == -1)
    m.Equation(x[2] - x[12] + x[2]*(x[1] - x[3]) == -1)
    m.Equation(x[3] - x[12] + x[3]*(x[2] - x[4]) == -1)
    m.Equation(x[4] - x[12] + x[4]*(x[3] - x[5]) == -1)
    m.Equation(x[5] - x[12] + x[5]*(x[4] - x[6]) == -1)
    m.Equation(x[6] - x[12] + x[6]*(x[5] - x[7]) == -1)
    m.Equation(x[7] - x[12] + x[7]*(x[6] - x[8]) == -1)
    m.Equation(x[8] - x[12] + x[8]*(x[7] - x[9]) == -1)
    m.Equation(x[9] - x[12] + x[9]*(x[8] - x[10]) == -1)
    m.Equation(x[10] - x[12] + x[10]*(x[9] - x[11]) == -1)
    m.Equation(x[11] - x[12] + x[11]*(x[10] - x[12]) == -1)
    m.Equation(x[12]*(x[11] - x[13]) == -1)
    m.Equation(x[13] - x[12] + x[13]*(x[12] - x[14]) == -1)
    m.Equation(x[14] - x[12] + x[14]*(x[13] - x[15]) == -1)
    m.Equation(x[15] - x[12] + x[15]*(x[14] - x[16]) == -1)
    m.Equation(x[16] - x[12] + x[16]*(x[15] - x[17]) == -1)
    m.Equation(x[17] - x[12] + x[17]*(x[16] - x[18]) == -1)
    m.Equation(x[18] - x[12] + x[18]*(x[17] - x[19]) == -1)
    m.Equation(x[19] - x[12] + x[19]*(x[18] - x[20]) == -1)
    m.Equation(x[20] - x[12] + x[20]*(x[19] - x[21]) == -1)
    m.Equation(x[21] - x[12] + x[21]*(x[20] - x[22]) == -1)
    m.Equation(x[22] - x[12] + x[22]*(x[21] - x[23]) == -1)
    m.Equation(x[23] - x[12] + x[23]*(x[22] - x[24]) == -1)
    m.Equation(x[0] - x[12] - x[0]*x[1] == -1)
    m.Equation(x[24] - x[12] + x[23]*x[24] == -1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
