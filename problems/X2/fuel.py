"""fuel

Set:          X2, MINLPLib
Application:  Unit Commitment
Type:         MINLP, minimize
Solver size:  24 variables (3 integer), 15 equations, 9 slacks
Model:        15 variables, 15 constraints (6 equalities), 32 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    8566.118962, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       fuel.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(100) for _ in range(3)]
    x += [m.Var(50, lb=50, ub=700) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=4000) for _ in range(2)]
    x.append(m.Var(2000, lb=2000, ub=4000))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[6] - 50*x[12] - 0.005*x[0]**2 - x[0] == 0)
    m.Equation(x[7] - 50*x[13] - 0.005*x[1]**2 - x[1] == 0)
    m.Equation(x[8] - 50*x[14] - 0.005*x[2]**2 - x[2] == 0)
    m.Equation(x[0] - 100*x[12] >= 0)
    m.Equation(x[1] - 100*x[13] >= 0)
    m.Equation(x[2] - 100*x[14] >= 0)
    m.Equation(x[0] - 500*x[12] <= 0)
    m.Equation(x[1] - 500*x[13] <= 0)
    m.Equation(x[2] - 500*x[14] <= 0)
    m.Equation(x[6] + x[9] == 3500)
    m.Equation(x[7] - x[9] + x[10] == 500)
    m.Equation(x[8] - x[10] + x[11] == 500)
    m.Equation(x[0] + x[3] >= 400)
    m.Equation(x[1] + x[4] >= 900)
    m.Equation(x[2] + x[5] >= 700)
    m.Minimize(0.0025*x[3]**2 + 6*x[3] + 0.0025*x[4]**2 + 6*x[4] + 0.0025*x[5]**2 + 6*x[5] + 900)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
