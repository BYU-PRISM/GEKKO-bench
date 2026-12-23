"""ex6_1_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 3 equations, 0 slacks
Model:        4 variables, 3 constraints (3 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions: log
Reference:    -0.0324645337336, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex6_1_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.00421, lb=1e-06, ub=1))
    x.append(m.Var(0.99579, lb=1e-06, ub=1))
    x.append(m.Var(0.0258947377097763, lb=0))
    x.append(m.Var(0.998699779997328, lb=0))
    m.Equation(x[2]*(x[0] + 0.159040857374844*x[1]) - x[0] == 0)
    m.Equation(x[3]*(0.307941026821595*x[0] + x[1]) - x[1] == 0)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(x[0]*(m.log(x[0]) + 0.06391) + x[1]*(m.log(x[1]) - 0.02875) + 0.925356626778358*(x[0]*x[3])
        + 0.746014540096753*(x[1]*x[2]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
