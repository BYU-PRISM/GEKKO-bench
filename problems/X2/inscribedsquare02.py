"""inscribedsquare02

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, maximize
Solver size:  8 variables (0 integer), 8 equations, 0 slacks
Model:        8 variables, 8 constraints (8 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: trigonometric
Reference:    0.9680145805, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       inscribedsquare02.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-3.14159265358979, lb=-3.14159265358979, ub=3.14159265358979))
    x.append(m.Var(-1.5707963267949, lb=-3.14159265358979, ub=3.14159265358979))
    x.append(m.Var(0, lb=-3.14159265358979, ub=3.14159265358979))
    x.append(m.Var(1.5707963267949, lb=-3.14159265358979, ub=3.14159265358979))
    x += [m.Var(1, lb=0) for _ in range(2)]
    x.append(m.Var(-1.10547073912851e-16))
    x.append(m.Var(3.84734138744358e-16))
    m.Equation(m.sin(x[0])*m.cos(x[0] - x[0]*x[0]) - x[6] == 0)
    m.Equation(m.sin(x[0])*x[0] - x[7] == 0)
    m.Equation(m.sin(x[1])*m.cos(x[1] - x[1]*x[1]) - x[4] - x[6] == 0)
    m.Equation(m.sin(x[1])*x[1] - x[5] - x[7] == 0)
    m.Equation(x[5] - x[6] + m.sin(x[2])*m.cos(x[2] - x[2]*x[2]) == 0)
    m.Equation(m.sin(x[2])*x[2] - x[4] - x[7] == 0)
    m.Equation(x[5] - x[4] - x[6] + m.sin(x[3])*m.cos(x[3] - x[3]*x[3]) == 0)
    m.Equation(m.sin(x[3])*x[3] - x[4] - x[5] - x[7] == 0)
    m.Maximize(x[4]**2 + x[5]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
