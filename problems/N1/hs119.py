"""hs119

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 119 in Hock-Schittkowski
Type:         NLP, minimize
Solver size:  16 variables (0 integer), 8 equations, 0 slacks
Model:        16 variables, 8 constraints (8 equalities), 53 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only
Reference:    244.899694954, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs119.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(10, lb=0, ub=5) for _ in range(16)]
    m.Equation(0.22*x[0] + 0.2*x[1] + 0.19*x[2] + 0.25*x[3] + 0.15*x[4] + 0.11*x[5] + 0.12*x[6] + 0.13*x[7] + x[8] == 2.5)
    m.Equation(1.82*x[3] - 1.46*x[0] - 1.3*x[2] - 1.15*x[4] + 0.8*x[6] + x[9] == 1.1)
    m.Equation(1.29*x[0] - 0.89*x[1] - 1.16*x[4] - 0.96*x[5] - 0.49*x[7] + x[10] == -3.1)
    m.Equation(0.95*x[2] - 1.1*x[0] - 1.06*x[1] - 0.54*x[3] - 1.78*x[5] - 0.41*x[6] + x[11] == -3.5)
    m.Equation(1.51*x[4] - 1.43*x[3] + 0.59*x[5] - 0.33*x[6] - 0.43*x[7] + x[12] == 1.3)
    m.Equation(1.62*x[4] - 1.72*x[1] - 0.33*x[2] + 1.24*x[5] + 0.21*x[6] - 0.26*x[7] + x[13] == 2.1)
    m.Equation(1.12*x[0] + 0.31*x[3] + 1.12*x[6] - 0.36*x[8] + x[14] == 2.3)
    m.Equation(0.45*x[1] + 0.26*x[2] - 1.1*x[3] + 0.58*x[4] - 1.03*x[6] + 0.1*x[7] + x[15] == -1.5)
    m.Minimize((x[0]**2 + x[0] + 1)*(x[0]**2 + x[0] + 1) + (x[0]**2 + x[0] + 1)*(x[3]**2 + x[3] + 1)
        + (x[0]**2 + x[0] + 1)*(x[6]**2 + x[6] + 1) + (x[0]**2 + x[0] + 1)*(x[7]**2 + x[7] + 1)
        + (x[0]**2 + x[0] + 1)*(x[15]**2 + x[15] + 1) + (x[1]**2 + x[1] + 1)*(x[1]**2 + x[1] + 1)
        + (x[1]**2 + x[1] + 1)*(x[2]**2 + x[2] + 1) + (x[1]**2 + x[1] + 1)*(x[6]**2 + x[6] + 1)
        + (x[1]**2 + x[1] + 1)*(x[9]**2 + x[9] + 1) + (x[2]**2 + x[2] + 1)*(x[2]**2 + x[2] + 1)
        + (x[2]**2 + x[2] + 1)*(x[6]**2 + x[6] + 1) + (x[2]**2 + x[2] + 1)*(x[8]**2 + x[8] + 1)
        + (x[2]**2 + x[2] + 1)*(x[9]**2 + x[9] + 1) + (x[2]**2 + x[2] + 1)*(x[13]**2 + x[13] + 1)
        + (x[3]**2 + x[3] + 1)*(x[3]**2 + x[3] + 1) + (x[3]**2 + x[3] + 1)*(x[6]**2 + x[6] + 1)
        + (x[3]**2 + x[3] + 1)*(x[10]**2 + x[10] + 1) + (x[3]**2 + x[3] + 1)*(x[14]**2 + x[14] + 1)
        + (x[4]**2 + x[4] + 1)*(x[4]**2 + x[4] + 1) + (x[4]**2 + x[4] + 1)*(x[5]**2 + x[5] + 1)
        + (x[4]**2 + x[4] + 1)*(x[9]**2 + x[9] + 1) + (x[4]**2 + x[4] + 1)*(x[11]**2 + x[11] + 1)
        + (x[4]**2 + x[4] + 1)*(x[15]**2 + x[15] + 1) + (x[5]**2 + x[5] + 1)*(x[5]**2 + x[5] + 1)
        + (x[5]**2 + x[5] + 1)*(x[7]**2 + x[7] + 1) + (x[5]**2 + x[5] + 1)*(x[14]**2 + x[14] + 1)
        + (x[6]**2 + x[6] + 1)*(x[6]**2 + x[6] + 1) + (x[6]**2 + x[6] + 1)*(x[10]**2 + x[10] + 1)
        + (x[6]**2 + x[6] + 1)*(x[12]**2 + x[12] + 1) + (x[7]**2 + x[7] + 1)*(x[7]**2 + x[7] + 1)
        + (x[7]**2 + x[7] + 1)*(x[9]**2 + x[9] + 1) + (x[7]**2 + x[7] + 1)*(x[14]**2 + x[14] + 1)
        + (x[8]**2 + x[8] + 1)*(x[8]**2 + x[8] + 1) + (x[8]**2 + x[8] + 1)*(x[11]**2 + x[11] + 1)
        + (x[8]**2 + x[8] + 1)*(x[15]**2 + x[15] + 1) + (x[9]**2 + x[9] + 1)*(x[9]**2 + x[9] + 1)
        + (x[9]**2 + x[9] + 1)*(x[13]**2 + x[13] + 1) + (x[10]**2 + x[10] + 1)*(x[10]**2 + x[10] + 1)
        + (x[10]**2 + x[10] + 1)*(x[11]**2 + x[11] + 1) + (x[10]**2 + x[10] + 1)*(x[12]**2 + x[12] + 1)
        + (x[11]**2 + x[11] + 1)*(x[13]**2 + x[13] + 1) + (x[12]**2 + x[12] + 1)*(x[12]**2 + x[12] + 1)
        + (x[12]**2 + x[12] + 1)*(x[13]**2 + x[13] + 1) + (x[13]**2 + x[13] + 1)*(x[13]**2 + x[13] + 1)
        + (x[14]**2 + x[14] + 1)*(x[14]**2 + x[14] + 1) + (x[15]**2 + x[15] + 1)*(x[15]**2 + x[15] + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
