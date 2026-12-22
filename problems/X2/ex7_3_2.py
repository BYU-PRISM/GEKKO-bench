"""ex7_3_2

Set:          X2, MINLPLib
Application:  robust stability analysis of a control system
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 7 equations, 7 slacks
Model:        4 variables, 7 constraints (0 equalities), 13 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; nonlinear constraints
Reference:    1.089863971, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex7_3_2.nl
Also in:      N5/ex7_3_2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(4)]
    m.Equation(x[0]**4*x[1]**4 - x[0]**4 - x[1]**4*x[2] <= 0)
    m.Equation(-x[0] - 0.25*x[3] <= -1.4)
    m.Equation(x[0] - 0.25*x[3] <= 1.4)
    m.Equation(-x[1] - 0.2*x[3] <= -1.5)
    m.Equation(x[1] - 0.2*x[3] <= 1.5)
    m.Equation(-x[2] - 0.2*x[3] <= -0.8)
    m.Equation(x[2] - 0.2*x[3] <= 0.8)
    m.Minimize(x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
