"""ex14_1_5

Set:          X2, MINLPLib
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 6 equations, 2 slacks
Model:        6 variables, 6 constraints (4 equalities), 23 linear or quadratic nonzeros
Features:     nonconvex; nonlinear constraints
Reference:    -1.476596624e-14, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex14_1_5.nl
Also in:      N5/ex14_1_5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-2, ub=2) for _ in range(5)]
    x.append(m.Var(0))
    m.Equation(x[0]*x[1]*x[2]*x[3]*x[4] - x[5] <= 1)
    m.Equation(-x[5] - x[0]*x[1]*x[2]*x[3]*x[4] <= -1)
    m.Equation(2*x[0] + x[1] + x[2] + x[3] + x[4] == 6)
    m.Equation(x[0] + 2*x[1] + x[2] + x[3] + x[4] == 6)
    m.Equation(x[0] + x[1] + 2*x[2] + x[3] + x[4] == 6)
    m.Equation(x[0] + x[1] + x[2] + 2*x[3] + x[4] == 6)
    m.Minimize(x[5])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
