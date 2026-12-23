"""ex6_2_14

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        4 variables, 2 constraints (2 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -0.695358189383, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_2_14.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.0583, lb=1e-07, ub=0.5))
    x.append(m.Var(0.4417, lb=1e-07, ub=0.5))
    x.append(m.Var(0.408, lb=1e-07, ub=0.5))
    x.append(m.Var(0.092, lb=1e-07, ub=0.5))
    m.Equation(x[0] + x[1] == 0.5)
    m.Equation(x[2] + x[3] == 0.5)
    m.Minimize(x[0]*(m.log(x[0]/(x[0] + x[2])) + m.log(x[0]/(x[0] + 0.095173*x[2])))
        + x[2]*(m.log(x[2]/(x[0] + x[2])) + m.log(x[2]/(0.30384*x[0] + x[2])))
        + (x[0] + 2.6738*x[2])*m.log(x[0] + 2.6738*x[2]) + (0.374*x[0] + x[2])*m.log(0.374*x[0] + x[2])
        + 2.6738*(x[2]*m.log(x[2]/(x[0] + 2.6738*x[2]))) + 0.374*(x[0]*m.log(x[0]/(0.374*x[0] + x[2])))
        + x[1]*(m.log(x[1]/(x[1] + x[3])) + m.log(x[1]/(x[1] + 0.095173*x[3])))
        + x[3]*(m.log(x[3]/(x[1] + x[3])) + m.log(x[3]/(0.30384*x[1] + x[3])))
        + (x[1] + 2.6738*x[3])*m.log(x[1] + 2.6738*x[3]) + (0.374*x[1] + x[3])*m.log(0.374*x[1] + x[3])
        + 2.6738*(x[3]*m.log(x[3]/(x[1] + 2.6738*x[3]))) + 0.374*(x[1]*m.log(x[1]/(0.374*x[1] + x[3])))
        - 3.6838*(x[0]*m.log(x[0])) - 1.59549*(x[2]*m.log(x[2])) - 3.6838*(x[1]*m.log(x[1]))
        - 1.59549*(x[3]*m.log(x[3])))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
