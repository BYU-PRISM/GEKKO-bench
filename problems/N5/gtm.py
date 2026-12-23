"""gtm

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  international gas trade
Type:         NLP, minimize
Solver size:  83 variables (0 integer), 24 equations, 24 slacks
Model:        59 variables, 24 constraints (0 equalities), 143 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; functions: log powers; fixed variables
Reference:    543.565093099, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       gtm.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=0.7128))
    x.append(m.Var(0, lb=0, ub=9.6525))
    x.append(m.Var(0, lb=0, ub=2.5245))
    x.append(m.Var(0, lb=0, ub=1.7028))
    x.append(m.Var(0, lb=0, ub=1.4256))
    x.append(m.Var(0, lb=0, ub=0.5148))
    x.append(m.Param(2.2))
    x.append(m.Param(0.2))
    x.append(m.Param(1.47))
    x.append(m.Param(1.38))
    x += [m.Var(0.2, lb=0.2) for _ in range(10)]
    x.append(m.Var(0, lb=0))
    x += [m.Var(0, lb=0, ub=0.067) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=0.033))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=0.3))
    x.append(m.Var(0, lb=0, ub=0.15))
    x.append(m.Var(0, lb=0, ub=0.1))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(0, lb=0, ub=0.34))
    x.append(m.Var(0, lb=0, ub=0.35))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=1.39))
    x.append(m.Var(0, lb=0, ub=1.06))
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=2.62))
    x.append(m.Var(0, lb=0, ub=3.73))
    x.append(m.Var(0, lb=0, ub=0.62))
    x.append(m.Var(0, lb=0, ub=2.3))
    x.append(m.Var(0, lb=0, ub=1.03))
    x.append(m.Var(0, lb=0, ub=0.12))
    x.append(m.Var(0, lb=0, ub=1.45))
    x.append(m.Var(0, lb=0, ub=1.46))
    x.append(m.Var(0, lb=0, ub=0.48))
    x.append(m.Var(0, lb=0, ub=0.14))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=0.1))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0, lb=0, ub=0.48))
    x.append(m.Var(0, lb=0, ub=0.8))
    x.append(m.Var(0, lb=0, ub=2.475))
    x.append(m.Var(0, lb=0, ub=3.7125))
    x.append(m.Var(0, lb=0, ub=0.297))
    x.append(m.Var(0, lb=0, ub=99))
    m.Equation(x[20] + x[21] + x[22] + x[23] + x[24] + x[25] - x[59] <= 0)
    m.Equation(x[26] + x[27] + x[28] + x[29] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] - x[60] <= 0)
    m.Equation(x[36] + x[37] - x[61] <= 0)
    m.Equation(x[38] - x[0] + x[39] <= 0)
    m.Equation(x[40] - x[1] + x[41] + x[42] + x[43] + x[44] + x[45] <= 0)
    m.Equation(x[46] - x[2] + x[47] + x[48] <= 0)
    m.Equation(x[49] - x[3] + x[50] + x[51] <= 0)
    m.Equation(x[52] - x[4] + x[53] + x[54] + x[55] + x[56] <= 0)
    m.Equation(x[57] - x[5] <= 0)
    m.Equation(x[58] - x[62] <= 0)
    m.Equation(x[20] - x[6] >= 0)
    m.Equation(x[36] - x[7] >= 0)
    m.Equation(x[26] - x[8] >= 0)
    m.Equation(x[27] - x[9] >= 0)
    m.Equation(x[28] - x[10] + x[37] + x[40] >= 0)
    m.Equation(x[21] - x[11] + x[29] + x[41] >= 0)
    m.Equation(x[22] - x[12] + x[30] + x[38] + x[42] >= 0)
    m.Equation(x[23] - x[13] + x[43] >= 0)
    m.Equation(x[24] - x[14] + x[31] + x[39] + x[44] + x[46] + x[49] + x[52] + x[58] >= 0)
    m.Equation(x[45] - x[15] + x[47] + x[50] >= 0)
    m.Equation(x[32] - x[16] + x[48] + x[53] >= 0)
    m.Equation(x[33] - x[17] + x[54] >= 0)
    m.Equation(x[25] - x[18] + x[34] + x[51] + x[55] + x[57] >= 0)
    m.Equation(x[35] - x[19] + x[56] >= 0)
    m.Minimize(0.0372*x[1] - 0.2187*x[3] + 0.25*x[20] + 2.29*x[21] + 2.22*x[22] + 2.03*x[23] + 1.96*x[24] + 2.13*x[25]
        + 0.4*x[26] + 0.9*x[27] + 1.15*x[28] + 1.1*x[29] + 1.1*x[30] + 0.8*x[31] + 0.8*x[32] + 0.65*x[33]
        + 0.7*x[34] + 0.65*x[35] + 1.5*x[37] + 0.72*x[38] + 0.46*x[39] + 2.12*x[40] + 1.08*x[41]
        + 1.01*x[42] + 0.82*x[43] + 0.75*x[44] + 0.04*x[45] + 0.86*x[46] + 0.14*x[47] + 0.64*x[48]
        + 0.77*x[49] + 0.05*x[50] + 0.94*x[51] + 0.53*x[52] + 0.31*x[53] + 0.58*x[54] + 0.7*x[55]
        + 1.91*x[56] + 0.43*x[57] + 6*x[58] + 2*x[62] - (-(4.84/x[6])) + 0.14/x[7] + 6.4827/x[8]
        + 6.6654/x[9] + 8.89583741831423*x[10]**(-0.666666666666667)
        + 20.7788808225955*x[11]**(-0.515151515151515) + 12.8222379289592*x[12]**(-0.538461538461538)
        + 112.274462577384*x[13]**(-0.123595505617978) + 78.984522912416*x[14]**(-0.538461538461538)
        + 325.606233858943*x[15]**(-0.19047619047619) + 19.9925533406708*x[16]**(-0.492537313432836)
        + 20.2959676146409*x[17]**(-0.851851851851852) + 34.6492709112034*x[18]**(-1.32558139534884)
        + 2.07326743881507*x[19]**(-0.754385964912281)
        - 6.47537234042553*m.log(1 - 0.102564102564103*x[1])
        - 0.489999999999999*m.log(1 - 1.38888888888889*x[0]) - 1.68*m.log(1 - 0.392156862745098*x[2])
        - 1.2271875*m.log(1 - 0.581395348837209*x[3])
        - 0.979999999999999*m.log(1 - 0.694444444444444*x[4]) - 0.35*m.log(1 - 1.92307692307692*x[5]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
