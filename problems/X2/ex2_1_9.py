"""ex2_1_9

Set:          X2, MINLPLib
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  10 variables (0 integer), 1 equation, 0 slacks
Model:        10 variables, 1 constraint (1 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only
Reference:    -0.375, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex2_1_9.nl
Also in:      N5/ex2_1_9
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(0.25, lb=0) for _ in range(4)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] == 1)
    m.Minimize(-(x[0]*x[1]) - x[1]*x[2] - x[2]*x[3] - x[3]*x[4] - x[4]*x[5] - x[5]*x[6] - x[6]*x[7] - x[7]*x[8]
        - x[8]*x[9] - x[0]*x[2] - x[1]*x[3] - x[2]*x[4] - x[3]*x[5] - x[4]*x[6] - x[5]*x[7] - x[6]*x[8]
        - x[7]*x[9] - x[0]*x[8] - x[0]*x[9] - x[1]*x[9] - x[0]*x[4] - x[3]*x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
