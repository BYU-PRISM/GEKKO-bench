"""sample

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  stratified sample design
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 2 equations, 2 slacks
Model:        4 variables, 2 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions:
              division
Reference:    726.668352134, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       sample.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(200, lb=100, ub=400000))
    x.append(m.Var(200, lb=100, ub=300000))
    x.append(m.Var(200, lb=100, ub=200000))
    x.append(m.Var(200, lb=100, ub=100000))
    m.Equation(4/x[0] + 2.25/x[1] + 1/x[2] + 0.25/x[3] <= 0.0401)
    m.Equation(0.16/x[0] + 0.36/x[1] + 0.64/x[2] + 0.64/x[3] <= 0.010085)
    m.Minimize(x[0] + x[1] + x[2] + x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
