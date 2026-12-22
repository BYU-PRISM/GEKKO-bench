"""ex7_2_10

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  20 variables (0 integer), 9 equations, 9 slacks
Model:        11 variables, 9 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; quadratic constraints; nonlinear
              constraints; functions: division
Reference:    0.1, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_10.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.01, lb=0.01, ub=10) for _ in range(11)]
    m.Equation(0.1*x[9] + x[6]*x[9] <= 1)
    m.Equation(10*(x[1]*x[3]) + 10*(x[1]*x[3]*x[6]**2) <= 1)
    m.Equation(1/x[3] - 100*(x[6]*x[9]) <= 1)
    m.Equation(x[9]/x[10] - 10*x[7] <= 1)
    m.Equation(x[2]*x[4]/x[1] - x[2]*x[4]*x[7]**2/x[1] <= 1)
    m.Equation(1/x[4] - 10*(x[7]*x[10])/x[1] <= 1)
    m.Equation(x[0]*x[5]/x[2] - x[0]*x[5]*x[8]**2/x[2] <= 1)
    m.Equation(1/x[5] - x[8]/x[2] <= 1)
    m.Equation(10*x[10] - 10*x[8] <= 1)
    m.Minimize(1/x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
