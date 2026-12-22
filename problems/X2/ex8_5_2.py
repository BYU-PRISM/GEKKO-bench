"""ex8_5_2

Set:          X2, MINLPLib
Application:  phase stability with an equation of state
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 4 equations, 0 slacks
Model:        6 variables, 4 constraints (4 equalities), 8 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              log division
Reference:    -1.150371653e-08, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex8_5_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.333333333333333) for _ in range(3)]
    x.append(m.Var(2))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[3]**3 - x[3]**2*(x[5] + 1) + x[4]*x[3] - x[4]*x[5] == 0)
    m.Equation(x[4] - 0.37943*(x[0]*x[0]) - 0.75885*(x[0]*x[1]) - 0.48991*(x[0]*x[2]) - 0.75885*(x[1]*x[0])
        - 0.8836*(x[1]*x[1]) - 0.23612*(x[1]*x[2]) - 0.48991*(x[2]*x[0]) - 0.23612*(x[2]*x[1])
        - 0.63263*(x[2]*x[2]) == 0)
    m.Equation(x[5] - 0.14998*x[0] - 0.14998*x[1] - 0.14998*x[2] == 0)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(m.log(x[0])*x[0] + m.log(x[1])*x[1] + m.log(x[2])*x[2] + x[5]/(x[3] - x[5]) - m.log(x[3] - x[5])
        - 2*x[4]/x[3] + 0.585616681390832*x[0] + 3.53797016206289*x[1] + 2.18345516206289*x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
