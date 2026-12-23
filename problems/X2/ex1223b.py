"""ex1223b

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  16 variables (4 integer), 9 equations, 9 slacks
Model:        7 variables, 9 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     convex; mixed binary; inequality constraints only; quadratic constraints; functions: log
Reference:    4.579582402, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex1223b.nl
Also in:      X3/ex1223b
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[4]**2 + x[0]**2 + x[1]**2 + x[2]**2 <= 5.5)
    m.Equation(x[3]**2 + x[1]**2 <= 1.64)
    m.Equation(x[4]**2 + x[2]**2 <= 4.25)
    m.Equation(x[3]**2 + x[2]**2 <= 4.64)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] <= 5)
    m.Equation(x[0] + x[5] <= 1.2)
    m.Equation(x[1] + x[3] <= 1.8)
    m.Equation(x[2] + x[4] <= 2.5)
    m.Equation(x[0] + x[6] <= 1.2)
    m.Minimize((x[5] - 1)**2 + (x[3] - 2)**2 + (x[4] - 1)**2 - m.log(x[6] + 1) + (x[0] - 1)**2 + (x[1] - 2)**2
        + (x[2] - 3)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
