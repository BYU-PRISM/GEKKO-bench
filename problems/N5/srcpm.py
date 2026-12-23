"""srcpm

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  65 variables (0 integer), 27 equations, 26 slacks
Model:        39 variables, 27 constraints (1 equalities), 157 linear or quadratic nonzeros
Features:     convexity not established; functions: powers
Reference:    2109.78182578, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       srcpm.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(12.8, lb=2))
    x.append(m.Var(13.8, lb=2))
    x.append(m.Var(8.3, lb=2))
    x.append(m.Var(4.2, lb=2))
    x.append(m.Var(8.6, lb=2))
    x.append(m.Var(3.1, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(13.6, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(1.1, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(1, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(16.4244058299284, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(8.9, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(4.4, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(7.1, lb=0))
    x.append(m.Var(0.8, lb=0))
    x.append(m.Var(5.56103683518173, lb=0))
    x.append(m.Var(0.312071787775987, lb=0))
    x.append(m.Var(1.73896316481828, lb=0))
    x.append(m.Var(2.5, lb=0))
    x.append(m.Var(2.7, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(13.6, lb=0, ub=13.6))
    x.append(m.Var(1.1, lb=0, ub=1.1))
    x.append(m.Var(1, lb=0, ub=1))
    x.append(m.Var(15.7244058299284, lb=0, ub=16.2))
    x.append(m.Var(8.9, lb=0, ub=8.9))
    x.append(m.Var(4.4, lb=0, ub=4.4))
    x.append(m.Var(3.1, lb=0, ub=3.1))
    x.append(m.Var(0.928008053710258, lb=0, ub=1.7))
    x.append(m.Var(0.268195340806014, lb=0, ub=1.9))
    x.append(m.Var(2.78989137704229, lb=0))
    x.append(m.Var(6.47831105055452, lb=0))
    x.append(m.Var(1560.6691675193))
    m.Equation(x[27] - x[7] - x[8] >= 0)
    m.Equation(x[28] - x[9] - x[10] >= 0)
    m.Equation(x[29] - x[11] - x[12] >= 0)
    m.Equation(x[30] - x[13] - x[14] >= -0.7)
    m.Equation(x[31] - x[15] - x[16] >= 0)
    m.Equation(x[32] - x[17] - x[18] >= 0)
    m.Equation(x[33] - x[5] - x[6] >= 0)
    m.Equation(0.35*x[7] + 0.34*x[8] + 0.5*x[9] + 0.49*x[10] + 0.68*x[11] + 0.67*x[12] - x[21] - x[22] + 0.99*x[25]
        + 0.99*x[26] - x[36] >= 0)
    m.Equation(0.38*x[13] + 0.38*x[14] + 0.48*x[15] + 0.47*x[16] + 0.66*x[17] + 0.65*x[18] - x[23] - x[24] - x[25]
        - x[26] - x[37] >= 0)
    m.Equation(0.2*x[5] - x[0] + 0.2*x[6] + 0.96*x[19] + 0.96*x[20] + 0.67*x[21] + 0.36*x[22] + 0.61*x[23]
        + 0.25*x[24] - x[34] >= 0)
    m.Equation(0.28*x[7] - x[1] + 0.28*x[8] + 0.25*x[9] + 0.25*x[10] + 0.2*x[11] + 0.2*x[12] + 0.26*x[13] + 0.26*x[14]
        + 0.23*x[15] + 0.23*x[16] + 0.18*x[17] + 0.18*x[18] + 0.07*x[21] + 0.18*x[22] + 0.02*x[23]
        + 0.1*x[24] + x[34] + 0.93*x[35] >= -0.5)
    m.Equation(0.8*x[5] - x[2] + 0.8*x[6] + 0.35*x[7] + 0.35*x[8] + 0.23*x[9] + 0.23*x[10] + 0.1*x[11] + 0.1*x[12]
        + 0.33*x[13] + 0.33*x[14] + 0.27*x[15] + 0.27*x[16] + 0.14*x[17] + 0.14*x[18] - x[19] - x[20]
        + 0.04*x[21] + 0.03*x[22] + 0.06*x[23] + 0.04*x[24] - x[35] >= 0)
    m.Equation(0.23*x[21] - x[3] + 0.42*x[22] + x[36] >= 0)
    m.Equation(0.3*x[23] - x[4] + 0.6*x[24] + x[37] >= -0.1)
    m.Equation(x[5] <= 3.4)
    m.Equation(x[6] <= 0)
    m.Equation(x[25] <= 2.7)
    m.Equation(x[26] <= 0.3)
    m.Equation(x[7] + x[9] + x[11] + x[13] + x[15] + x[17] <= 50.5)
    m.Equation(x[8] + x[10] + x[12] + x[14] + x[16] + x[18] <= 7.5)
    m.Equation(x[19] <= 7.1)
    m.Equation(x[20] <= 0.8)
    m.Equation(x[21] + x[23] <= 7.3)
    m.Equation(x[22] + x[24] <= 2.9)
    m.Equation(x[23] - 0.83*x[21] <= 3.9)
    m.Equation(x[24] <= 2.5)
    m.Equation(0.3*x[34] - 0.45*x[7] - 0.5*x[8] - 0.45*x[9] - 0.5*x[10] - 0.45*x[11] - 0.5*x[12] - 0.5*x[13]
        - 0.55*x[14] - 0.5*x[15] - 0.55*x[16] - 0.5*x[17] - 0.55*x[18] - 0.41*x[19] - 0.5*x[20]
        - 0.27*x[21] - 0.45*x[22] - 0.32*x[23] - 0.28*x[24] - 0.9*x[25] - x[26] - 32*x[27] - 32*x[28]
        - 32*x[29] - 32*x[30] - 32*x[31] - 32*x[32] - 32*x[33] + x[38] == 0)
    m.Minimize(x[38] + 3865470.56640001*x[0]**(-4) + 5130022.82472*x[1]**(-4) + 423446.8691225*x[2]**(-4)
        + 1808.40439881057*x[3]**(-2.33333333333333) + 17313.2956782741*x[4]**(-2.33333333333333))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
