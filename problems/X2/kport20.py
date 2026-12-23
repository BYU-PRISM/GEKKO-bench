"""kport20

Set:          X2, MINLPLib
Application:  Portfolio Optimization
Type:         MINLP, minimize
Solver size:  107 variables (40 integer), 27 equations, 6 slacks
Model:        101 variables, 27 constraints (21 equalities), 73 linear or quadratic nonzeros
Features:     nonconvex; mixed binary and integer; nonlinear constraints; functions: powers
Reference:    31.8092982, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kport20.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.4, lb=0.4, ub=1) for _ in range(38)]
    x.append(m.Var(102.14, lb=102.14))
    x.append(m.Var(176.07, lb=176.07))
    x += [m.Var(0, lb=0, ub=28, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=25, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=13, integer=integer))
    x.append(m.Var(0, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=11, integer=integer))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=3, integer=integer))
    x.append(m.Var(0, lb=0, ub=19, integer=integer))
    x.append(m.Var(0, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=3, integer=integer))
    x += [m.Var(0, lb=0, ub=2, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=28, integer=integer) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=15, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=7, integer=integer) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=6, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x.append(m.Var(0, lb=0, ub=1, integer=integer))
    x.append(m.Var(0, lb=0, ub=11, integer=integer))
    x.append(m.Var(0, lb=0, ub=7, integer=integer))
    x.append(m.Var(0, lb=0, ub=4, integer=integer))
    x.append(m.Var(0, lb=0, ub=2, integer=integer))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(19)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(x[78] - 0.98488578017961*x[38]**0.5 - 0.98488578017961*x[39]**0.5 == 0)
    m.Equation(x[80] - 0.000384615384615385*(x[40]*x[0]*x[38] + x[59]*x[19]*x[39]) == -1)
    m.Equation(x[81] - 0.000434782608695652*(x[41]*x[1]*x[38] + x[60]*x[20]*x[39]) == -1)
    m.Equation(x[82] - 0.000588235294117647*(x[42]*x[2]*x[38] + x[61]*x[21]*x[39]) == -1)
    m.Equation(x[83] - 0.00188679245283019*(x[43]*x[3]*x[38] + x[62]*x[22]*x[39]) == -1)
    m.Equation(x[84] - 0.00188679245283019*(x[44]*x[4]*x[38] + x[63]*x[23]*x[39]) == -1)
    m.Equation(x[85] - 0.00357142857142857*(x[45]*x[5]*x[38] + x[64]*x[24]*x[39]) == -1)
    m.Equation(x[86] - 0.004*(x[46]*x[6]*x[38] + x[65]*x[25]*x[39]) == -1)
    m.Equation(x[87] - 0.00434782608695652*(x[47]*x[7]*x[38] + x[66]*x[26]*x[39]) == -1)
    m.Equation(x[88] - 0.00625*(x[48]*x[8]*x[38] + x[67]*x[27]*x[39]) == -1)
    m.Equation(x[89] - 0.0111111111111111*(x[49]*x[9]*x[38] + x[68]*x[28]*x[39]) == -1)
    m.Equation(x[90] - 0.0142857142857143*(x[50]*x[10]*x[38] + x[69]*x[29]*x[39]) == -1)
    m.Equation(x[91] - 0.00256410256410256*(x[51]*x[11]*x[38] + x[70]*x[30]*x[39]) == -1)
    m.Equation(x[92] - 0.004*(x[52]*x[12]*x[38] + x[71]*x[31]*x[39]) == -1)
    m.Equation(x[93] - 0.00625*(x[53]*x[13]*x[38] + x[72]*x[32]*x[39]) == -1)
    m.Equation(x[94] - 0.01*(x[54]*x[14]*x[38] + x[73]*x[33]*x[39]) == -1)
    m.Equation(x[95] - 0.0142857142857143*(x[55]*x[15]*x[38] + x[74]*x[34]*x[39]) == -1)
    m.Equation(x[96] - 0.02*(x[56]*x[16]*x[38] + x[75]*x[35]*x[39]) == -1)
    m.Equation(x[97] - 0.02*(x[57]*x[17]*x[38] + x[76]*x[36]*x[39]) == -1)
    m.Equation(x[98] - 0.02*(x[58]*x[18]*x[38] + x[77]*x[37]*x[39]) == -1)
    m.Equation(x[79] - 2.45*x[99] - 2.45*x[100] == 0)
    m.Equation(6*x[40] + 6*x[41] + 6*x[42] + 6*x[43] + 6*x[44] + 6*x[45] + 6*x[46] + 6*x[47] + 6*x[48] + 6*x[49]
        + 6*x[50] + 6*x[51] + 6*x[52] + 6*x[53] + 6*x[54] + 6*x[55] + 6*x[56] + 6*x[57] + 6*x[58]
        - 168*x[99] <= 0)
    m.Equation(6*x[59] + 6*x[60] + 6*x[61] + 6*x[62] + 6*x[63] + 6*x[64] + 6*x[65] + 6*x[66] + 6*x[67] + 6*x[68]
        + 6*x[69] + 6*x[70] + 6*x[71] + 6*x[72] + 6*x[73] + 6*x[74] + 6*x[75] + 6*x[76] + 6*x[77]
        - 168*x[100] <= 0)
    m.Equation(x[38] - 102.14*x[99] >= 0)
    m.Equation(x[39] - 176.07*x[100] >= 0)
    m.Equation(x[38] - 250*x[99] <= 0)
    m.Equation(x[39] - 250*x[100] <= 0)
    m.Minimize(x[78] + x[79])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
