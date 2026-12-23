"""ex9_1_7

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  bilevel program written with its optimality conditions
Type:         LP, minimize
Solver size:  35 variables (0 integer), 21 equations, 12 slacks
Model:        23 variables, 21 constraints (9 equalities), 61 linear or quadratic nonzeros
Reference:    -50.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex9_1_7.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(17)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(6)]
    m.Equation(x[3] - x[2] + x[4] + x[5] == 1)
    m.Equation(2*x[0] - x[2] + 2*x[3] - 0.5*x[4] + x[6] == 1)
    m.Equation(2*x[1] + 2*x[2] - x[3] - 0.5*x[4] + x[7] == 1)
    m.Equation(x[8] - x[2] == 0)
    m.Equation(x[9] - x[3] == 0)
    m.Equation(x[10] - x[4] == 0)
    m.Equation(2*x[13] - x[11] - x[12] - x[14] == -1)
    m.Equation(x[11] + 2*x[12] - x[13] - x[15] == -1)
    m.Equation(x[11] - 0.5*x[12] - 0.5*x[13] - x[16] == -2)
    m.Equation(x[11] - 10*x[17] <= 0)
    m.Equation(x[12] - 10*x[18] <= 0)
    m.Equation(x[13] - 10*x[19] <= 0)
    m.Equation(x[14] - 10*x[20] <= 0)
    m.Equation(x[15] - 10*x[21] <= 0)
    m.Equation(x[16] - 10*x[22] <= 0)
    m.Equation(x[5] + 10*x[17] <= 10)
    m.Equation(x[6] + 10*x[18] <= 10)
    m.Equation(x[7] + 10*x[19] <= 10)
    m.Equation(x[8] + 10*x[20] <= 10)
    m.Equation(x[9] + 10*x[21] <= 10)
    m.Equation(x[10] + 10*x[22] <= 10)
    m.Minimize(4*x[2] - 8*x[0] - 4*x[1] - 40*x[3] + 4*x[4])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
