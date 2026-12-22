"""inscribedsquare03

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, maximize
Solver size:  8 variables (0 integer), 8 equations, 0 slacks
Model:        8 variables, 8 constraints (8 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; nonlinear constraints; functions: trigonometric; nonsmooth
Reference:    23.84938133, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       inscribedsquare03.nl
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
    x.append(m.Var(-1.31922501777732e-15))
    x.append(m.Var(-4.93480220054468))
    m.Equation(m.cos(x[0] - x[0]*x[0])*m.sin(x[0]) - x[6] - x[0]*x[0]*m.sin(3*m.abs(x[0]) + 2*x[0]) == 0)
    m.Equation(m.sin(x[0])*x[0] - x[7] + 0.5*(x[0]*x[0]*m.cos(x[0])) == 0)
    m.Equation(m.cos(x[1] - x[1]*x[1])*m.sin(x[1]) - x[4] - x[6] - x[1]*x[1]*m.sin(3*m.abs(x[1]) + 2*x[1]) == 0)
    m.Equation(m.sin(x[1])*x[1] - x[5] - x[7] + 0.5*(x[1]*x[1]*m.cos(x[1])) == 0)
    m.Equation(x[5] - x[6] + m.cos(x[2] - x[2]*x[2])*m.sin(x[2]) - x[2]*x[2]*m.sin(3*m.abs(x[2]) + 2*x[2]) == 0)
    m.Equation(m.sin(x[2])*x[2] - x[4] - x[7] + 0.5*(x[2]*x[2]*m.cos(x[2])) == 0)
    m.Equation(x[5] - x[4] - x[6] + m.cos(x[3] - x[3]*x[3])*m.sin(x[3]) - x[3]*x[3]*m.sin(3*m.abs(x[3]) + 2*x[3]) == 0)
    m.Equation(m.sin(x[3])*x[3] - x[4] - x[5] - x[7] + 0.5*(x[3]*x[3]*m.cos(x[3])) == 0)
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
