"""ex8_5_6

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase stability with an equation of state
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 4 equations, 0 slacks
Model:        6 variables, 4 constraints (4 equalities), 12 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints; functions: log division
Reference:    -0.00116748695221, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       ex8_5_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.333333333333333) for _ in range(3)]
    x.append(m.Var(2))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[3]**3 - (1 - x[5])*x[3]**2 + (x[4] - 3*x[5]**2 - 2*x[5])*x[3] - x[4]*x[5] + x[5]**3 + x[5]**2 == 0)
    m.Equation(x[4] - 0.142724*(x[0]*x[0]) - 0.206577*(x[0]*x[1]) - 0.342119*(x[0]*x[2]) - 0.206577*(x[1]*x[0])
        - 0.323084*(x[1]*x[1]) - 0.547748*(x[1]*x[2]) - 0.342119*(x[2]*x[0]) - 0.547748*(x[2]*x[1])
        - 0.968906*(x[2]*x[2]) == 0)
    m.Equation(x[5] - 0.0815247*x[0] - 0.0907391*x[1] - 0.13705*x[2] == 0)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(1.42876598488588*x[0] + 1.27098480432594*x[1] + 1.62663700075562*x[2] + x[3] + x[0]*m.log(x[0])
        + x[1]*m.log(x[1]) + x[2]*m.log(x[2]) - m.log(x[3] - x[5])
        - 0.353553390593274*(x[4]*m.log((x[3] + 2.41421356237309*x[5])/(x[3] - 0.414213562373095*x[5])))/x[5] - 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
