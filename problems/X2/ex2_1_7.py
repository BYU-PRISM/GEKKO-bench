"""ex2_1_7

Set:          X2, MINLPLib
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  30 variables (0 integer), 10 equations, 10 slacks
Model:        20 variables, 10 constraints (0 equalities), 164 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -4150.410134, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex2_1_7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(1.04289, lb=0))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(1.74674, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(0.43147, lb=0))
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(4.43305, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(15.85893, lb=0))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(16.4889, lb=0))
    m.Equation(7*x[1] - 3*x[0] - 5*x[3] + x[4] + x[5] + 2*x[7] - x[8] - x[9] - 9*x[10] + 3*x[11] + 5*x[12] + x[15]
        + 7*x[16] - 7*x[17] - 4*x[18] - 6*x[19] <= -5)
    m.Equation(7*x[0] - 5*x[2] + x[3] + x[4] + 2*x[6] - x[7] - x[8] - 9*x[9] + 3*x[10] + 5*x[11] + x[14] + 7*x[15]
        - 7*x[16] - 4*x[17] - 6*x[18] - 3*x[19] <= 2)
    m.Equation(x[2] - 5*x[1] + x[3] + 2*x[5] - x[6] - x[7] - 9*x[8] + 3*x[9] + 5*x[10] + x[13] + 7*x[14] - 7*x[15]
        - 4*x[16] - 6*x[17] - 3*x[18] + 7*x[19] <= -1)
    m.Equation(x[1] - 5*x[0] + x[2] + 2*x[4] - x[5] - x[6] - 9*x[7] + 3*x[8] + 5*x[9] + x[12] + 7*x[13] - 7*x[14]
        - 4*x[15] - 6*x[16] - 3*x[17] + 7*x[18] <= -3)
    m.Equation(x[0] + x[1] + 2*x[3] - x[4] - x[5] - 9*x[6] + 3*x[7] + 5*x[8] + x[11] + 7*x[12] - 7*x[13] - 4*x[14]
        - 6*x[15] - 3*x[16] + 7*x[17] - 5*x[19] <= 5)
    m.Equation(x[0] + 2*x[2] - x[3] - x[4] - 9*x[5] + 3*x[6] + 5*x[7] + x[10] + 7*x[11] - 7*x[12] - 4*x[13] - 6*x[14]
        - 3*x[15] + 7*x[16] - 5*x[18] + x[19] <= 4)
    m.Equation(2*x[1] - x[2] - x[3] - 9*x[4] + 3*x[5] + 5*x[6] + x[9] + 7*x[10] - 7*x[11] - 4*x[12] - 6*x[13]
        - 3*x[14] + 7*x[15] - 5*x[17] + x[18] + x[19] <= -1)
    m.Equation(2*x[0] - x[1] - x[2] - 9*x[3] + 3*x[4] + 5*x[5] + x[8] + 7*x[9] - 7*x[10] - 4*x[11] - 6*x[12] - 3*x[13]
        + 7*x[14] - 5*x[16] + x[17] + x[18] <= 0)
    m.Equation(3*x[3] - x[0] - x[1] - 9*x[2] + 5*x[4] + x[7] + 7*x[8] - 7*x[9] - 4*x[10] - 6*x[11] - 3*x[12] + 7*x[13]
        - 5*x[15] + x[16] + x[17] + 2*x[19] <= 9)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] <= 40)
    m.Minimize(-(0.5*((x[0] - 2)**2 + 2*(x[1] - 2)**2 + 3*(x[2] - 2)**2 + 4*(x[3] - 2)**2 + 5*(x[4] - 2)**2 + 6*(x[5] - 2)**2
        + 7*(x[6] - 2)**2 + 8*(x[7] - 2)**2 + 9*(x[8] - 2)**2 + 10*(x[9] - 2)**2 + 11*(x[10] - 2)**2
        + 12*(x[11] - 2)**2 + 13*(x[12] - 2)**2 + 14*(x[13] - 2)**2 + 15*(x[14] - 2)**2
        + 16*(x[15] - 2)**2 + 17*(x[16] - 2)**2 + 18*(x[17] - 2)**2 + 19*(x[18] - 2)**2
        + 20*(x[19] - 2)**2)))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
