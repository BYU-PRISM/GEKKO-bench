"""ex14_1_3

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 4 equations, 4 slacks
Model:        3 variables, 4 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints; nonlinear constraints; functions:
              exp
Reference:    -9.95419311543e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex14_1_3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(5.49e-06, lb=5.49e-06, ub=4.553))
    x.append(m.Var(0.0021961, lb=0.0021961, ub=18.21))
    x.append(m.Var(0))
    m.Equation(10000*(x[0]*x[1]) - x[2] <= 1)
    m.Equation(-x[2] - 10000*(x[0]*x[1]) <= -1)
    m.Equation(m.exp(-x[0]) - x[2] + m.exp(-x[1]) <= 1.001)
    m.Equation(-x[2] - m.exp(-x[1]) - m.exp(-x[0]) <= -1.001)
    m.Minimize(x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
