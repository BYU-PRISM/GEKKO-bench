"""optcntrl

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  optimal control problem
Type:         NLP, minimize
Solver size:  30 variables (0 integer), 21 equations, 1 slack
Model:        29 variables, 21 constraints (20 equalities), 70 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; fixed variables
Reference:    549.999999996, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       optcntrl.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Param(10))
    x += [m.Var(0) for _ in range(9)]
    x.append(m.Var(0, lb=0))
    x.append(m.Param(0))
    x += [m.Var(0, lb=-1) for _ in range(9)]
    x.append(m.Param(0))
    x += [m.Var(0, lb=-0.2, ub=0.2) for _ in range(10)]
    m.Equation(-(0.5*(x[0]*x[0])) - 0.5*(x[1]*x[1]) - 0.5*(x[2]*x[2]) - 0.5*(x[3]*x[3]) - 0.5*(x[4]*x[4])
        - 0.5*(x[5]*x[5]) - 0.5*(x[6]*x[6]) - 0.5*(x[7]*x[7]) - 0.5*(x[8]*x[8]) - 0.5*(x[9]*x[9])
        - 0.5*(x[10]*x[10]) <= 0)
    m.Equation(0.004*x[0] - x[11] + x[12] - 0.2*x[22] + 0.01*(x[11]*x[11]) == 0)
    m.Equation(0.004*x[1] - x[12] + x[13] - 0.2*x[23] + 0.01*(x[12]*x[12]) == 0)
    m.Equation(0.004*x[2] - x[13] + x[14] - 0.2*x[24] + 0.01*(x[13]*x[13]) == 0)
    m.Equation(0.004*x[3] - x[14] + x[15] - 0.2*x[25] + 0.01*(x[14]*x[14]) == 0)
    m.Equation(0.004*x[4] - x[15] + x[16] - 0.2*x[26] + 0.01*(x[15]*x[15]) == 0)
    m.Equation(0.004*x[5] - x[16] + x[17] - 0.2*x[27] + 0.01*(x[16]*x[16]) == 0)
    m.Equation(0.004*x[6] - x[17] + x[18] - 0.2*x[28] + 0.01*(x[17]*x[17]) == 0)
    m.Equation(0.004*x[7] - x[18] + x[19] - 0.2*x[29] + 0.01*(x[18]*x[18]) == 0)
    m.Equation(0.004*x[8] - x[19] + x[20] - 0.2*x[30] + 0.01*(x[19]*x[19]) == 0)
    m.Equation(0.004*x[9] - x[20] + x[21] - 0.2*x[31] + 0.01*(x[20]*x[20]) == 0)
    m.Equation(x[1] - x[0] - 0.2*x[11] == 0)
    m.Equation(x[2] - x[1] - 0.2*x[12] == 0)
    m.Equation(x[3] - x[2] - 0.2*x[13] == 0)
    m.Equation(x[4] - x[3] - 0.2*x[14] == 0)
    m.Equation(x[5] - x[4] - 0.2*x[15] == 0)
    m.Equation(x[6] - x[5] - 0.2*x[16] == 0)
    m.Equation(x[7] - x[6] - 0.2*x[17] == 0)
    m.Equation(x[8] - x[7] - 0.2*x[18] == 0)
    m.Equation(x[9] - x[8] - 0.2*x[19] == 0)
    m.Equation(x[10] - x[9] - 0.2*x[20] == 0)
    m.Minimize(0.5*(x[0]*x[0]) + 0.5*(x[1]*x[1]) + 0.5*(x[2]*x[2]) + 0.5*(x[3]*x[3]) + 0.5*(x[4]*x[4])
        + 0.5*(x[5]*x[5]) + 0.5*(x[6]*x[6]) + 0.5*(x[7]*x[7]) + 0.5*(x[8]*x[8]) + 0.5*(x[9]*x[9])
        + 0.5*(x[10]*x[10]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
