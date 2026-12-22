"""house

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  geometry
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 8 equations, 4 slacks
Model:        8 variables, 8 constraints (4 equalities), 16 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -4500.00000169, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       house.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(30))
    x += [m.Var(0) for _ in range(2)]
    x.append(m.Var(68, lb=40, ub=68))
    x.append(m.Var(0))
    x.append(m.Var(56, lb=56, ub=100))
    x.append(m.Var(0, ub=3000))
    x.append(m.Var(0))
    m.Equation(x[6] - x[4]*x[3] - x[0]*x[1] == 0)
    m.Equation(x[7] - x[0]*x[2] == 0)
    m.Equation(x[1]*(x[3] - x[0]) >= 1500)
    m.Equation(x[5] - x[1] - x[4] == 0)
    m.Equation(x[0] - 0.333333333333333*x[3] >= 0)
    m.Equation(x[0] - 0.5*x[3] <= 0)
    m.Equation(x[2] - 0.5*x[1] - x[4] == 0)
    m.Equation(x[4] - 0.5*x[1] >= 0)
    m.Minimize(-x[6] - x[7])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
