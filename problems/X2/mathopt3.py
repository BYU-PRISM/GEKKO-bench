"""mathopt3

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  9 variables (0 integer), 7 equations, 3 slacks
Model:        6 variables, 7 constraints (4 equalities), 18 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: trigonometric
Reference:    4.999598787e-12, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       mathopt3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(10))
    x.append(m.Var(-10))
    x += [m.Var(10) for _ in range(3)]
    x.append(m.Var(-10))
    m.Equation(x[4] - x[3] + x[5] + x[0]**2 - m.sin(x[1]) == 0)
    m.Equation(x[0]*x[2] - x[4] - x[1]*x[3]*x[0] - m.sin(x[5] - x[0] - x[2]) == 0)
    m.Equation(x[1]*x[5]*m.cos(x[4]) - m.sin(x[2]*x[3]) + x[1] - x[4] == 0)
    m.Equation(x[0]*x[1] - x[2]**2 - x[3]*x[4] - x[5]**2 == 0)
    m.Equation(2*x[0] + 5*x[1] + x[2] + x[3] <= 1)
    m.Equation(3*x[0] - 2*x[1] + x[2] - 4*x[3] <= 0)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] <= 2)
    m.Minimize((x[0] + x[1])**2 + (x[2] - x[4])**2 + (x[5] - x[3])**2 + 2*(x[0] + x[2] - x[3])**2
        + (x[1] - x[0] + x[2] - x[3])**2 + 10*m.sin(x[0] + x[4] - x[5])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
