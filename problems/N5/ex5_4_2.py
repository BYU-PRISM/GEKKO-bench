"""ex5_4_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  heat exchanger network design
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 6 equations, 6 slacks
Model:        8 variables, 6 constraints (0 equalities), 15 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    7512.23013379, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex5_4_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(100, lb=100, ub=10000))
    x += [m.Var(1000, lb=1000, ub=10000) for _ in range(2)]
    x += [m.Var(10, lb=10, ub=1000) for _ in range(5)]
    m.Equation(x[0] + 833.333333333333*x[3] - x[0]*x[5] <= 83333.3333333333)
    m.Equation(1250*x[4] - 1250*x[3] + x[1]*x[3] - x[1]*x[6] <= 0)
    m.Equation(x[2]*x[4] - 2500*x[4] - x[2]*x[7] <= -1250000)
    m.Equation(x[3] + x[5] <= 400)
    m.Equation(x[4] - x[3] + x[6] <= 300)
    m.Equation(x[7] - x[4] <= 100)
    m.Minimize(x[0] + x[1] + x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
