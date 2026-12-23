"""ex7_2_5

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  generalized geometric programming
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 6 equations, 6 slacks
Model:        5 variables, 6 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; inequality constraints only; quadratic constraints; nonlinear constraints; functions:
              division
Reference:    10122.4911568, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex7_2_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(78, lb=78, ub=102))
    x += [m.Var(27, lb=27, ub=45) for _ in range(2)]
    x.append(m.Var(33, lb=33, ub=45))
    x.append(m.Var(27, lb=27, ub=45))
    m.Equation(2.584e-05*(x[1]*x[2]) - 6.663e-05*(x[3]*x[2]) - 7.34e-05*(x[0]*x[4]) <= 1)
    m.Equation(0.000853007*(x[3]*x[2]) + 9.395e-05*(x[0]*x[4]) - 0.00033085*(x[1]*x[2]) <= 1)
    m.Equation(1330.3294/(x[3]*x[2]) - 0.42*x[0]/x[2] - 0.30586*x[1]**2/x[3]/x[2] <= 1)
    m.Equation(0.00024186*(x[3]*x[2]) + 0.00010159*(x[0]*x[3]) + 7.379e-05*x[1]**2 <= 1)
    m.Equation(2275.1327/(x[1]*x[2]) - 0.2668*x[0]/x[2] - 0.40584*x[4]/x[2] <= 1)
    m.Equation(0.00029955*(x[1]*x[2]) + 7.992e-05*(x[0]*x[1]) + 0.00012157*(x[1]*x[4]) <= 1)
    m.Minimize(37.2392*x[0] + 5.3578*x[1]**2 + 0.8357*(x[0]*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
