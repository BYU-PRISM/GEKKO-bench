"""nvs20

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  24 variables (5 integer), 8 equations, 8 slacks
Model:        16 variables, 8 constraints (0 equalities), 53 linear or quadratic nonzeros
Features:     convexity not established; mixed integer; inequality constraints only
Reference:    230.9221652, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       nvs20.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=200) for _ in range(11)]
    x += [m.Var(1, lb=0, ub=200, integer=integer) for _ in range(5)]
    m.Equation(0.11*x[0] + 0.12*x[1] + 0.13*x[2] + x[3] + 0.22*x[11] + 0.2*x[12] + 0.19*x[13] + 0.25*x[14]
        + 0.15*x[15] >= 2.5)
    m.Equation(0.8*x[1] + x[4] - 1.46*x[11] - 1.3*x[13] + 1.82*x[14] - 1.15*x[15] >= 1.1)
    m.Equation(x[5] - 0.96*x[0] - 0.49*x[2] + 1.29*x[11] - 0.89*x[12] - 1.16*x[15] >= -3.1)
    m.Equation(x[6] - 1.78*x[0] - 0.41*x[1] - 1.1*x[11] - 1.06*x[12] + 0.95*x[13] - 0.54*x[14] >= -3.5)
    m.Equation(0.59*x[0] - 0.33*x[1] - 0.43*x[2] + x[7] - 1.43*x[14] + 1.51*x[15] >= 1.3)
    m.Equation(1.24*x[0] + 0.21*x[1] - 0.26*x[2] + x[8] - 1.72*x[12] - 0.33*x[13] + 1.62*x[15] >= 2.1)
    m.Equation(1.12*x[1] - 0.36*x[3] + x[9] + 1.12*x[11] + 0.31*x[14] >= 2.3)
    m.Equation(0.1*x[2] - 1.03*x[1] + x[10] + 0.45*x[12] + 0.26*x[13] - 1.1*x[14] + 0.58*x[15] >= -1.5)
    m.Minimize((x[11]**2 + x[11] + 1)**2 + (x[11]**2 + x[11] + 1)*(x[14]**2 + x[14] + 1)
        + (x[11]**2 + x[11] + 1)*(x[1]**2 + x[1] + 1) + (x[11]**2 + x[11] + 1)*(x[2]**2 + x[2] + 1)
        + (x[11]**2 + x[11] + 1)*(x[10]**2 + x[10] + 1) + (x[12]**2 + x[12] + 1)**2
        + (x[12]**2 + x[12] + 1)*(x[13]**2 + x[13] + 1) + (x[12]**2 + x[12] + 1)*(x[1]**2 + x[1] + 1)
        + (x[12]**2 + x[12] + 1)*(x[4]**2 + x[4] + 1) + (x[13]**2 + x[13] + 1)**2
        + (x[13]**2 + x[13] + 1)*(x[1]**2 + x[1] + 1) + (x[13]**2 + x[13] + 1)*(x[3]**2 + x[3] + 1)
        + (x[13]**2 + x[13] + 1)*(x[4]**2 + x[4] + 1) + (x[13]**2 + x[13] + 1)*(x[8]**2 + x[8] + 1)
        + (x[14]**2 + x[14] + 1)**2 + (x[14]**2 + x[14] + 1)*(x[1]**2 + x[1] + 1)
        + (x[14]**2 + x[14] + 1)*(x[5]**2 + x[5] + 1) + (x[14]**2 + x[14] + 1)*(x[9]**2 + x[9] + 1)
        + (x[15]**2 + x[15] + 1)**2 + (x[15]**2 + x[15] + 1)*(x[0]**2 + x[0] + 1)
        + (x[15]**2 + x[15] + 1)*(x[4]**2 + x[4] + 1) + (x[15]**2 + x[15] + 1)*(x[6]**2 + x[6] + 1)
        + (x[15]**2 + x[15] + 1)*(x[10]**2 + x[10] + 1) + (x[0]**2 + x[0] + 1)**2
        + (x[0]**2 + x[0] + 1)*(x[2]**2 + x[2] + 1) + (x[0]**2 + x[0] + 1)*(x[9]**2 + x[9] + 1)
        + (x[1]**2 + x[1] + 1)**2 + (x[1]**2 + x[1] + 1)*(x[5]**2 + x[5] + 1)
        + (x[1]**2 + x[1] + 1)*(x[7]**2 + x[7] + 1) + (x[2]**2 + x[2] + 1)**2
        + (x[2]**2 + x[2] + 1)*(x[4]**2 + x[4] + 1) + (x[2]**2 + x[2] + 1)*(x[9]**2 + x[9] + 1)
        + (x[3]**2 + x[3] + 1)**2 + (x[3]**2 + x[3] + 1)*(x[6]**2 + x[6] + 1)
        + (x[3]**2 + x[3] + 1)*(x[10]**2 + x[10] + 1) + (x[4]**2 + x[4] + 1)**2
        + (x[4]**2 + x[4] + 1)*(x[8]**2 + x[8] + 1) + (x[5]**2 + x[5] + 1)**2
        + (x[5]**2 + x[5] + 1)*(x[7]**2 + x[7] + 1) + (x[6]**2 + x[6] + 1)**2
        + (x[6]**2 + x[6] + 1)*(x[8]**2 + x[8] + 1) + (x[7]**2 + x[7] + 1)**2
        + (x[7]**2 + x[7] + 1)*(x[8]**2 + x[8] + 1) + (x[8]**2 + x[8] + 1)**2 + (x[9]**2 + x[9] + 1)**2
        + (x[10]**2 + x[10] + 1)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
