"""ex9_1_9

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  bilevel program written with its optimality conditions
Type:         LP, minimize
Solver size:  27 variables (0 integer), 16 equations, 10 slacks
Model:        17 variables, 16 constraints (6 equalities), 41 linear or quadratic nonzeros
Reference:    2.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex9_1_9.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(5)]
    m.Equation(x[2] - x[0] - 0.5*x[1] == -2)
    m.Equation(x[1] - 0.25*x[0] + x[3] == 2)
    m.Equation(x[0] + 0.5*x[1] + x[4] == 8)
    m.Equation(x[0] - 2*x[1] + x[5] == 2)
    m.Equation(x[6] - x[1] == 0)
    m.Equation(x[7] - 10*x[12] <= 0)
    m.Equation(x[8] - 10*x[13] <= 0)
    m.Equation(x[9] - 10*x[14] <= 0)
    m.Equation(x[10] - 10*x[15] <= 0)
    m.Equation(x[11] - 10*x[16] <= 0)
    m.Equation(x[2] + 10*x[12] <= 10)
    m.Equation(x[3] + 10*x[13] <= 10)
    m.Equation(x[4] + 10*x[14] <= 10)
    m.Equation(x[5] + 10*x[15] <= 10)
    m.Equation(x[6] + 10*x[16] <= 10)
    m.Equation(x[8] - 0.5*x[7] + 0.5*x[9] - 2*x[10] - x[11] == 1)
    m.Minimize(x[0] + x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
