"""ex6_1_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 6 equations, 0 slacks
Model:        8 variables, 6 constraints (6 equalities), 8 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions: log
Reference:    -0.0201983216931, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_1_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.4993, lb=1e-07, ub=0.5))
    x.append(m.Var(0.0007, lb=1e-07, ub=0.5))
    x.append(m.Var(0.3441, lb=1e-07, ub=0.5))
    x.append(m.Var(0.1559, lb=1e-07, ub=0.5))
    x.append(m.Var(0.901221308981222, lb=0))
    x.append(m.Var(0.0274569351394739, lb=0))
    x.append(m.Var(0.691165161172019, lb=0))
    x.append(m.Var(0.998619236157215, lb=0))
    m.Equation(x[4]*(x[0] + 0.159040857374844*x[2]) - x[0] == 0)
    m.Equation(x[5]*(x[1] + 0.159040857374844*x[3]) - x[1] == 0)
    m.Equation(x[6]*(0.307941026821595*x[0] + x[2]) - x[2] == 0)
    m.Equation(x[7]*(0.307941026821595*x[1] + x[3]) - x[3] == 0)
    m.Equation(x[0] + x[1] == 0.5)
    m.Equation(x[2] + x[3] == 0.5)
    m.Minimize(x[0]*(m.log(x[0]) - m.log(x[0] + x[2])) + x[2]*(m.log(x[2]) - m.log(x[0] + x[2]))
        + x[1]*(m.log(x[1]) - m.log(x[1] + x[3])) + x[3]*(m.log(x[3]) - m.log(x[1] + x[3]))
        + 0.925356626778358*(x[0]*x[6]) + 0.746014540096753*(x[2]*x[4]) + 0.925356626778358*(x[1]*x[7])
        + 0.746014540096753*(x[3]*x[5]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
