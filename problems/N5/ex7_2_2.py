"""ex7_2_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 5 equations, 1 slack
Model:        6 variables, 5 constraints (4 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; nonlinear constraints; functions: sqrt
Reference:    -0.388812185015, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_2.nl
Also in:      N5/ex8_1_8
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
    x += [m.Var(1e-05, lb=1e-05, ub=16) for _ in range(2)]
    m.Equation(x[0] + 0.09755988*(x[0]*x[4]) == 1)
    m.Equation(x[1] - x[0] + 0.0965842812*(x[1]*x[5]) == 0)
    m.Equation(x[0] + x[2] + 0.0391908*(x[2]*x[4]) == 1)
    m.Equation(x[1] - x[0] - x[2] + x[3] + 0.03527172*(x[3]*x[5]) == 0)
    m.Equation(m.sqrt(x[4]) + m.sqrt(x[5]) <= 4)
    m.Minimize(-x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
