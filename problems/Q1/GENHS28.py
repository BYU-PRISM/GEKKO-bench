"""GENHS28

Set:          Q1, Maros-Meszaros convex QP
Application:  Hock-Schittkowski QP
Type:         QP, minimize
Solver size:  10 variables (0 integer), 8 equations, 0 slacks
Model:        10 variables, 8 constraints (8 equalities), 62 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    0.927173693766, best known (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       GENHS28.QPS
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(10)]
    m.Equation(x[0] + 2*x[1] + 3*x[2] == 1)
    m.Equation(x[1] + 2*x[2] + 3*x[3] == 1)
    m.Equation(x[2] + 2*x[3] + 3*x[4] == 1)
    m.Equation(x[3] + 2*x[4] + 3*x[5] == 1)
    m.Equation(x[4] + 2*x[5] + 3*x[6] == 1)
    m.Equation(x[5] + 2*x[6] + 3*x[7] == 1)
    m.Equation(x[6] + 2*x[7] + 3*x[8] == 1)
    m.Equation(x[7] + 2*x[8] + 3*x[9] == 1)
    m.Minimize(x[0]**2 + 2*x[0]*x[1] + 2*x[1]**2 + 2*x[1]*x[2] + 2*x[2]**2 + 2*x[2]*x[3] + 2*x[3]**2 + 2*x[3]*x[4]
        + 2*x[4]**2 + 2*x[4]*x[5] + 2*x[5]**2 + 2*x[5]*x[6] + 2*x[6]**2 + 2*x[6]*x[7] + 2*x[7]**2
        + 2*x[7]*x[8] + 2*x[8]**2 + 2*x[8]*x[9] + x[9]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
