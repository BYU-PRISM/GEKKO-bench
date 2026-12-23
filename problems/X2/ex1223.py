"""ex1223

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  20 variables (4 integer), 13 equations, 9 slacks
Model:        11 variables, 13 constraints (4 equalities), 22 linear or quadratic nonzeros
Features:     convex; mixed binary; quadratic constraints; functions: log
Reference:    4.579582402, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1223.nl
Also in:      X1/ex1223, X1/st_e14, X2/st_e14, X3/ex1223, X3/st_e14
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(x[4]**2 + x[0]**2 + x[1]**2 + x[2]**2 <= 5.5)
    m.Equation(x[3]**2 + x[1]**2 <= 1.64)
    m.Equation(x[4]**2 + x[2]**2 <= 4.25)
    m.Equation(x[3]**2 + x[2]**2 <= 4.64)
    m.Equation(x[0] + x[1] + x[2] + x[7] + x[8] + x[9] <= 5)
    m.Equation(x[0] + x[7] <= 1.2)
    m.Equation(x[1] + x[8] <= 1.8)
    m.Equation(x[2] + x[9] <= 2.5)
    m.Equation(x[0] + x[10] <= 1.2)
    m.Equation(x[5] - x[7] == 0)
    m.Equation(x[3] - x[8] == 0)
    m.Equation(x[4] - x[9] == 0)
    m.Equation(x[6] - x[10] == 0)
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
