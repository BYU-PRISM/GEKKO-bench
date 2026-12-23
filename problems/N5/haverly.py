"""haverly

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  pooling
Type:         NLP, minimize
Solver size:  14 variables (0 integer), 9 equations, 2 slacks
Model:        12 variables, 9 constraints (7 equalities), 28 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -400.00000194, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       haverly.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(5)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x += [m.Var(1, lb=0) for _ in range(2)]
    m.Equation(x[2]*(x[0] + x[1]) - 3*x[5] - x[6] == 0)
    m.Equation(x[2]*x[0] - 2.5*x[0] - 0.5*x[10] <= 0)
    m.Equation(0.5*x[11] - 1.5*x[1] + x[2]*x[1] <= 0)
    m.Equation(x[3] - 6*x[5] - 16*x[6] - 10*x[7] == 0)
    m.Equation(x[4] - 9*x[8] - 15*x[9] == 0)
    m.Equation(x[8] - x[0] - x[10] == 0)
    m.Equation(x[9] - x[1] - x[11] == 0)
    m.Equation(x[5] - x[0] - x[1] + x[6] == 0)
    m.Equation(x[7] - x[10] - x[11] == 0)
    m.Minimize(x[3] - x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
