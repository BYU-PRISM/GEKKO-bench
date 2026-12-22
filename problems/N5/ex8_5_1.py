"""ex8_5_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase stability with an equation of state
Type:         NLP, minimize
Solver size:  7 variables (0 integer), 5 equations, 1 slack
Model:        6 variables, 5 constraints (4 equalities), 13 linear or quadratic nonzeros
Features:     convexity not established; quadratic constraints; nonlinear constraints; functions: log division
Reference:    -5.84329453701e-06, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex8_5_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.6967, lb=0))
    x.append(m.Var(0.209, lb=0))
    x.append(m.Var(0.0943, lb=0))
    x.append(m.Var(0.26249, lb=0))
    x += [m.Var(0) for _ in range(2)]
    m.Equation(x[3]**3 - (x[5] + 1)*x[3]**2 + x[4]*x[3] - x[4]*x[5] == 0)
    m.Equation(x[4] - 0.37943*(x[0]*x[0]) - 0.75885*(x[0]*x[1]) - 0.48991*(x[0]*x[2]) - 0.75885*(x[1]*x[0])
        - 0.8836*(x[1]*x[1]) - 0.23612*(x[1]*x[2]) - 0.48991*(x[2]*x[0]) - 0.23612*(x[2]*x[1])
        - 0.63263*(x[2]*x[2]) == 0)
    m.Equation(x[5] - 0.14998*x[0] - 0.14998*x[1] - 0.14998*x[2] == 0)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Equation(x[3] - x[5] >= 0)
    m.Minimize(0.430983578191493*x[0] + 3.80082402249182*x[1] + 2.92297302249182*x[2] + x[0]*m.log(x[0])
        + x[1]*m.log(x[1]) + x[2]*m.log(x[2]) + x[5]/(x[3] - x[5]) - m.log(x[3] - x[5]) - 2*x[4]/x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
