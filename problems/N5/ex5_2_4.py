"""ex5_2_4

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  pooling and blending
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 6 equations, 5 slacks
Model:        7 variables, 6 constraints (1 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -450.00000443, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex5_2_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(3)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    m.Equation(x[2]*x[3] + x[2]*x[4] <= 50)
    m.Equation((3*x[0] + x[1] + x[2] - 2.5)*x[3] - 0.5*x[5] <= 0)
    m.Equation(0.5*x[6] + (3*x[0] + x[1] + x[2] - 1.5)*x[4] <= 0)
    m.Equation(x[3] + x[5] <= 100)
    m.Equation(x[4] + x[6] <= 200)
    m.Equation(x[0] + x[1] + x[2] == 1)
    m.Minimize(x[5] - 5*x[6] - (15 - 6*x[0] - 16*x[1] - 15*x[2])*x[4] - (9 - 6*x[0] - 16*x[1] - 15*x[2])*x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
