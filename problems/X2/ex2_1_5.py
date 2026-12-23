"""ex2_1_5

Set:          X2, MINLPLib
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  21 variables (0 integer), 11 equations, 11 slacks
Model:        10 variables, 11 constraints (0 equalities), 104 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -268.0146315, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex2_1_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1, lb=0, ub=1))
    x.append(m.Var(0.90755, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(1, lb=0, ub=1))
    x.append(m.Var(0.71509, lb=0, ub=1))
    x.append(m.Var(1, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0.91698, lb=0, ub=1))
    x += [m.Var(1, lb=0, ub=1) for _ in range(2)]
    m.Equation(-(2*x[0]) - 6*x[1] - x[2] - 3*x[4] - 3*x[5] - 2*x[6] - 6*x[7] - 2*x[8] - 2*x[9] <= -4)
    m.Equation(6*x[0] - 5*x[1] + 8*x[2] - 3*x[3] + x[5] + 3*x[6] + 8*x[7] + 9*x[8] - 3*x[9] <= 22)
    m.Equation(6*x[1] - 5*x[0] + 5*x[2] + 3*x[3] + 8*x[4] - 8*x[5] + 9*x[6] + 2*x[7] - 9*x[9] <= -6)
    m.Equation(9*x[0] + 5*x[1] - 9*x[3] + x[4] - 8*x[5] + 3*x[6] - 9*x[7] - 9*x[8] - 3*x[9] <= -23)
    m.Equation(7*x[1] - 8*x[0] - 4*x[2] - 5*x[3] - 9*x[4] + x[5] - 7*x[6] - x[7] + 3*x[8] - 2*x[9] <= -12)
    m.Equation(7*x[8] - 7*x[0] - 5*x[1] - 2*x[2] - 6*x[4] - 6*x[5] - 7*x[6] - 6*x[7] + 7*x[9] <= -3)
    m.Equation(x[0] - 3*x[1] - 3*x[2] - 4*x[3] - x[4] - 4*x[6] + x[7] + 6*x[8] <= 1)
    m.Equation(x[0] - 2*x[1] + 6*x[2] + 9*x[3] - 7*x[5] + 9*x[6] - 9*x[7] - 6*x[8] + 4*x[9] <= 12)
    m.Equation(6*x[1] - 4*x[0] + 7*x[2] + 2*x[3] + 2*x[4] + 6*x[6] + 6*x[7] - 7*x[8] + 4*x[9] <= 15)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] <= 9)
    m.Equation(-x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] <= -1)
    m.Minimize(10*x[7] + 10*x[8] + 10*x[9]
        - 0.5*(10*(x[0]*x[0]) + 10*(x[1]*x[1]) + 10*(x[2]*x[2]) + 10*(x[3]*x[3]) + 10*(x[4]*x[4]) + 10*(x[5]*x[5])
        + 10*(x[6]*x[6]))
        - 20*x[0] - 80*x[1] - 20*x[2] - 50*x[3] - 60*x[4] - 90*x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
