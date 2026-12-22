"""ex14_1_9

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  system of nonlinear equations, all solutions
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 5 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: exp
              division
Reference:    -9.96949949456e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex14_1_9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100, lb=100, ub=1000))
    x.append(m.Var(0))
    m.Equation(0.00335570469798658*x[0] - x[1] + 4510067.11409396*(x[0]*m.exp(-(7548.11926028431/x[0])))
        - 2020510067.11409*m.exp(-(7548.11926028431/x[0])) <= 1)
    m.Equation(2020510067.11409*m.exp(-(7548.11926028431/x[0])) - 0.00335570469798658*x[0] - x[1]
        - 4510067.11409396*(x[0]*m.exp(-(7548.11926028431/x[0]))) <= -1)
    m.Minimize(x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
