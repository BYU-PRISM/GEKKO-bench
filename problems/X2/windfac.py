"""windfac

Set:          X2, MINLPLib
Application:  Winding Factor of Electrical Machines
Type:         MINLP, minimize
Solver size:  14 variables (3 integer), 13 equations, 0 slacks
Model:        14 variables, 13 constraints (13 equalities), 13 linear or quadratic nonzeros
Features:     nonconvex; mixed integer; equality constraints only; quadratic constraints; nonlinear
              constraints; functions: trigonometric division
Reference:    0.2544872983, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       windfac.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1.5))
    x.append(m.Var(1))
    x += [m.Var(0) for _ in range(6)]
    x.append(m.Var(1.3, lb=1, ub=10, integer=integer))
    x.append(m.Var(15.4, lb=1, ub=100, integer=integer))
    x.append(m.Var(2.8, lb=1, ub=100, integer=integer))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(0.8, lb=0.8))
    m.Equation(x[0] - 12.566370616/x[9] == 0)
    m.Equation(m.sin(0.5*x[0])*x[8]*x[2] - m.sin(0.5*(x[8]*x[0])) == 0)
    m.Equation(x[5] - m.sin(1.570796327*x[10]/x[1]) == 0)
    m.Equation(x[13] - x[5]*x[2] == 0)
    m.Equation(m.sin(1.5*x[0])*x[8]*x[3] - m.sin(1.5*(x[8]*x[0])) == 0)
    m.Equation(x[6] - m.sin(4.712388981*x[10]/x[1]) == 0)
    m.Equation(x[11] - x[6]*x[3] == 0)
    m.Equation(m.sin(2.5*x[0])*x[8]*x[4] - m.sin(2.5*(x[8]*x[0])) == 0)
    m.Equation(x[7] - m.sin(7.853981635*x[10]/x[1]) == 0)
    m.Equation(x[12] - x[7]*x[4] == 0)
    m.Equation(x[9] - 12*x[8] == 0)
    m.Equation(x[1] - 0.25*x[9] == 0)
    m.Equation(x[10] - x[1] == -1)
    m.Minimize(x[11]*x[11] + x[12]*x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
