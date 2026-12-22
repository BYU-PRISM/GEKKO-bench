"""ex8_5_4

Set:          X2, MINLPLib
Application:  phase stability with an equation of state
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 4 equations, 0 slacks
Model:        5 variables, 4 constraints (4 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              log division
Reference:    -0.0004251471009, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex8_5_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5) for _ in range(2)]
    x.append(m.Var(2))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[2]**3 - x[2]**2 + (x[3] - x[4]**2 - x[4])*x[2] - x[3]*x[4] == 0)
    m.Equation(x[3] - 0.352565*(x[0]*x[0]) - 0.844083*(x[0]*x[1]) - 0.844083*(x[1]*x[0]) - 2.14335*(x[1]*x[1]) == 0)
    m.Equation(x[4] - 0.12932*x[0] - 0.271567*x[1] == 0)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(m.log(x[0])*x[0] + m.log(x[1])*x[1] - m.log(x[2] - x[4]) + x[2] - m.log(x[4]/x[2] + 1)*x[3]/x[4]
        + 0.362259780811985*x[0] + 3.27527428318836*x[1] - 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
