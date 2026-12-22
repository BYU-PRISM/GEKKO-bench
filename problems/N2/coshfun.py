"""coshfun

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear minmax problem
Type:         NLP, minimize
Solver size:  81 variables (0 integer), 20 equations, 20 slacks
Model:        61 variables, 20 constraints (0 equalities), 79 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              hyperbolic
Checked:      model equals the source; not solved in the time limit
Source:       coshfun.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(61)]
    m.Equation(2*x[2] + x[5] + x[60] - x[2]*x[2] - m.cosh(x[1]) - 2*(x[0]*x[0]*x[2]) >= 0)
    m.Equation(2*x[5] - x[0] + x[8] + x[60] - x[5]*x[5] - m.cosh(x[4]) - 2*(x[3]*x[3]*x[5]) >= 0)
    m.Equation(2*x[8] - x[3] + x[11] + x[60] - x[8]*x[8] - m.cosh(x[7]) - 2*(x[6]*x[6]*x[8]) >= 0)
    m.Equation(2*x[11] - x[6] + x[14] + x[60] - x[11]*x[11] - m.cosh(x[10]) - 2*(x[9]*x[9]*x[11]) >= 0)
    m.Equation(2*x[14] - x[9] + x[17] + x[60] - x[14]*x[14] - m.cosh(x[13]) - 2*(x[12]*x[12]*x[14]) >= 0)
    m.Equation(2*x[17] - x[12] + x[20] + x[60] - x[17]*x[17] - m.cosh(x[16]) - 2*(x[15]*x[15]*x[17]) >= 0)
    m.Equation(2*x[20] - x[15] + x[23] + x[60] - x[20]*x[20] - m.cosh(x[19]) - 2*(x[18]*x[18]*x[20]) >= 0)
    m.Equation(2*x[23] - x[18] + x[26] + x[60] - x[23]*x[23] - m.cosh(x[22]) - 2*(x[21]*x[21]*x[23]) >= 0)
    m.Equation(2*x[26] - x[21] + x[29] + x[60] - x[26]*x[26] - m.cosh(x[25]) - 2*(x[24]*x[24]*x[26]) >= 0)
    m.Equation(2*x[29] - x[24] + x[32] + x[60] - x[29]*x[29] - m.cosh(x[28]) - 2*(x[27]*x[27]*x[29]) >= 0)
    m.Equation(2*x[32] - x[27] + x[35] + x[60] - x[32]*x[32] - m.cosh(x[31]) - 2*(x[30]*x[30]*x[32]) >= 0)
    m.Equation(2*x[35] - x[30] + x[38] + x[60] - x[35]*x[35] - m.cosh(x[34]) - 2*(x[33]*x[33]*x[35]) >= 0)
    m.Equation(2*x[38] - x[33] + x[41] + x[60] - x[38]*x[38] - m.cosh(x[37]) - 2*(x[36]*x[36]*x[38]) >= 0)
    m.Equation(2*x[41] - x[36] + x[44] + x[60] - x[41]*x[41] - m.cosh(x[40]) - 2*(x[39]*x[39]*x[41]) >= 0)
    m.Equation(2*x[44] - x[39] + x[47] + x[60] - x[44]*x[44] - m.cosh(x[43]) - 2*(x[42]*x[42]*x[44]) >= 0)
    m.Equation(2*x[47] - x[42] + x[50] + x[60] - x[47]*x[47] - m.cosh(x[46]) - 2*(x[45]*x[45]*x[47]) >= 0)
    m.Equation(2*x[50] - x[45] + x[53] + x[60] - x[50]*x[50] - m.cosh(x[49]) - 2*(x[48]*x[48]*x[50]) >= 0)
    m.Equation(2*x[53] - x[48] + x[56] + x[60] - x[53]*x[53] - m.cosh(x[52]) - 2*(x[51]*x[51]*x[53]) >= 0)
    m.Equation(2*x[56] - x[51] + x[59] + x[60] - x[56]*x[56] - m.cosh(x[55]) - 2*(x[54]*x[54]*x[56]) >= 0)
    m.Equation(2*x[59] - x[54] + x[60] - x[59]*x[59] - m.cosh(x[58]) - 2*(x[57]*x[57]*x[59]) >= 0)
    m.Minimize(x[60])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
