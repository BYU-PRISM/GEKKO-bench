"""ex2_1_10

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  30 variables (0 integer), 10 equations, 10 slacks
Model:        20 variables, 10 constraints (0 equalities), 200 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    49318.0156974, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex2_1_10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    x.append(m.Var(4.348, lb=0))
    x += [m.Var(0, lb=0) for _ in range(7)]
    x.append(m.Var(62.609, lb=0))
    x += [m.Var(0, lb=0) for _ in range(6)]
    m.Equation(3*x[0] + 5*x[1] + 5*x[2] + 6*x[3] + 4*x[4] + 4*x[5] + 5*x[6] + 6*x[7] + 4*x[8] + 4*x[9] + 8*x[10]
        + 4*x[11] + 2*x[12] + x[13] + x[14] + x[15] + 2*x[16] + x[17] + 7*x[18] + 3*x[19] <= 380)
    m.Equation(5*x[0] + 4*x[1] + 5*x[2] + 4*x[3] + x[4] + 4*x[5] + 4*x[6] + 2*x[7] + 5*x[8] + 2*x[9] + 3*x[10]
        + 6*x[11] + x[12] + 7*x[13] + 7*x[14] + 5*x[15] + 8*x[16] + 7*x[17] + 2*x[18] + x[19] <= 415)
    m.Equation(x[0] + 5*x[1] + 2*x[2] + 4*x[3] + 7*x[4] + 3*x[5] + x[6] + 5*x[7] + 7*x[8] + 6*x[9] + x[10] + 7*x[11]
        + 2*x[12] + 4*x[13] + 7*x[14] + 5*x[15] + 3*x[16] + 4*x[17] + x[18] + 2*x[19] <= 385)
    m.Equation(3*x[0] + 2*x[1] + 6*x[2] + 3*x[3] + 2*x[4] + x[5] + 6*x[6] + x[7] + 7*x[8] + 3*x[9] + 7*x[10] + 7*x[11]
        + 8*x[12] + 2*x[13] + 3*x[14] + 4*x[15] + 5*x[16] + 8*x[17] + x[18] + 2*x[19] <= 405)
    m.Equation(6*x[0] + 6*x[1] + 6*x[2] + 4*x[3] + 5*x[4] + 2*x[5] + 2*x[6] + 4*x[7] + 3*x[8] + 2*x[9] + 7*x[10]
        + 5*x[11] + 3*x[12] + 6*x[13] + 7*x[14] + 5*x[15] + 8*x[16] + 4*x[17] + 6*x[18] + 3*x[19] <= 470)
    m.Equation(5*x[0] + 5*x[1] + 2*x[2] + x[3] + 3*x[4] + 5*x[5] + 5*x[6] + 7*x[7] + 4*x[8] + 3*x[9] + 4*x[10] + x[11]
        + 7*x[12] + 3*x[13] + 8*x[14] + 3*x[15] + x[16] + 6*x[17] + 2*x[18] + 8*x[19] <= 415)
    m.Equation(3*x[0] + 6*x[1] + 6*x[2] + 3*x[3] + x[4] + 6*x[5] + x[6] + 6*x[7] + 7*x[8] + x[9] + 4*x[10] + 3*x[11]
        + x[12] + 4*x[13] + 3*x[14] + 6*x[15] + 4*x[16] + 6*x[17] + 5*x[18] + 4*x[19] <= 400)
    m.Equation(x[0] + 2*x[1] + x[2] + 7*x[3] + 8*x[4] + 7*x[5] + 6*x[6] + 5*x[7] + 8*x[8] + 7*x[9] + 2*x[10] + 3*x[11]
        + 5*x[12] + 5*x[13] + 4*x[14] + 5*x[15] + 4*x[16] + 2*x[17] + 2*x[18] + 8*x[19] <= 460)
    m.Equation(8*x[0] + 5*x[1] + 2*x[2] + 5*x[3] + 3*x[4] + 8*x[5] + x[6] + 3*x[7] + 3*x[8] + 5*x[9] + 4*x[10]
        + 5*x[11] + 5*x[12] + 6*x[13] + x[14] + 7*x[15] + x[16] + 2*x[17] + 2*x[18] + 4*x[19] <= 400)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[12] + x[13]
        + x[14] + x[15] + x[16] + x[17] + x[18] + x[19] <= 200)
    m.Minimize(21*(x[10] + 52)**2 + 49*(x[11] + 3)**2 + 24*(x[12] - 81)**2 + 45.5*(x[13] - 30)**2
        + 5.5*(x[14] + 85)**2 + 31.5*(x[15] - 68)**2 + 30.5*(x[16] - 27)**2 + 30.5*(x[17] + 81)**2
        + 19*(x[18] - 97)**2 + 13*(x[19] + 73)**2 - 31.5*(x[0] + 19)**2 - 7.5*(x[1] + 27)**2
        - 22*(x[2] + 23)**2 - 45.5*(x[3] + 53)**2 - 22.5*(x[4] + 42)**2 - 25*(x[5] - 26)**2
        - 44.5*(x[6] + 33)**2 - 29*(x[7] + 23)**2 - 43*(x[8] - 41)**2 - 41*(x[9] - 19)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
