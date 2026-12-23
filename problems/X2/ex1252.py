"""ex1252

Set:          X2, MINLPLib
Application:  Pump configuration problem
Type:         MINLP, minimize
Solver size:  60 variables (15 integer), 43 equations, 21 slacks
Model:        39 variables, 43 constraints (22 equalities), 81 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints
Reference:    128893.741, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1252.nl
Also in:      X1/ex1252
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=3) for _ in range(6)]
    x += [m.Var(983.333333333333, lb=0, ub=2950) for _ in range(3)]
    x += [m.Var(133.333333333333, lb=0, ub=400) for _ in range(3)]
    x += [m.Var(116.666666666667, lb=0, ub=350) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=80))
    x.append(m.Var(0, lb=0, ub=25))
    x.append(m.Var(0, lb=0, ub=45))
    x += [m.Var(0.333333333333333, lb=0, ub=1) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(15)]
    m.Equation(x[15] - 19.9*(0.000338983050847458*x[6])**3 - 0.161*((0.000338983050847458*x[6])**2*x[12])
        + 1.90169491525424e-07*(x[12]**2*x[6]) == 0)
    m.Equation(x[16] - 1.21*(0.000338983050847458*x[7])**3 - 0.0644*((0.000338983050847458*x[7])**2*x[13])
        + 1.91186440677966e-07*(x[13]**2*x[7]) == 0)
    m.Equation(x[17] - 6.52*(0.000338983050847458*x[8])**3 - 0.102*((0.000338983050847458*x[8])**2*x[14])
        + 7.86440677966102e-08*(x[14]**2*x[8]) == 0)
    m.Equation(x[9] - 0.00023593220338983*(x[6]*x[12]) - 629*(0.000338983050847458*x[6])**2 + 0.0116*x[12]**2 == 0)
    m.Equation(x[10] - 0.001*(x[7]*x[13]) - 215*(0.000338983050847458*x[7])**2 + 0.115*x[13]**2 == 0)
    m.Equation(x[11] - 0.000179661016949153*(x[8]*x[14]) - 361*(0.000338983050847458*x[8])**2 + 0.00946*x[14]**2 == 0)
    m.Equation(0.00285714285714286*(x[12]*x[0]) - x[21] == 0)
    m.Equation(0.00285714285714286*(x[13]*x[1]) - x[22] == 0)
    m.Equation(0.00285714285714286*(x[14]*x[2]) - x[23] == 0)
    m.Equation(0.0025*(x[9]*x[3]) - x[18] == 0)
    m.Equation(0.0025*(x[10]*x[4]) - x[19] == 0)
    m.Equation(0.0025*(x[11]*x[5]) - x[20] == 0)
    m.Equation(x[21] + x[22] + x[23] == 1)
    m.Equation(0.000338983050847458*x[6] - x[18] <= 0)
    m.Equation(0.000338983050847458*x[7] - x[19] <= 0)
    m.Equation(0.000338983050847458*x[8] - x[20] <= 0)
    m.Equation(0.0125*x[15] - x[18] <= 0)
    m.Equation(0.04*x[16] - x[19] <= 0)
    m.Equation(0.0222222222222222*x[17] - x[20] <= 0)
    m.Equation(0.0025*x[9] - x[18] <= 0)
    m.Equation(0.0025*x[10] - x[19] <= 0)
    m.Equation(0.0025*x[11] - x[20] <= 0)
    m.Equation(0.00285714285714286*x[12] - x[18] <= 0)
    m.Equation(0.00285714285714286*x[13] - x[19] <= 0)
    m.Equation(0.00285714285714286*x[14] - x[20] <= 0)
    m.Equation(x[21] - x[18] <= 0)
    m.Equation(x[22] - x[19] <= 0)
    m.Equation(x[23] - x[20] <= 0)
    m.Equation(x[0] - 3*x[18] <= 0)
    m.Equation(x[1] - 3*x[19] <= 0)
    m.Equation(x[2] - 3*x[20] <= 0)
    m.Equation(x[3] - 3*x[18] <= 0)
    m.Equation(x[4] - 3*x[19] <= 0)
    m.Equation(x[5] - 3*x[20] <= 0)
    m.Equation(x[0] - x[24] - 2*x[25] == 0)
    m.Equation(x[1] - x[26] - 2*x[27] == 0)
    m.Equation(x[2] - x[28] - 2*x[29] == 0)
    m.Equation(x[3] - x[30] - 2*x[31] == 0)
    m.Equation(x[4] - x[32] - 2*x[33] == 0)
    m.Equation(x[5] - x[34] - 2*x[35] == 0)
    m.Equation(x[18] - x[36] == 0)
    m.Equation(x[19] - x[37] == 0)
    m.Equation(x[20] - x[38] == 0)
    m.Minimize((1800*x[15] + 6329.03)*x[0]*x[3]*x[18] + (1800*x[16] + 2489.31)*x[1]*x[4]*x[19]
        + (1800*x[17] + 3270.27)*x[2]*x[5]*x[20])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
