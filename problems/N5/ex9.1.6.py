"""ex9.1.6

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  bilevel program written with its optimality conditions
Type:         MILP, minimize
Solver size:  32 variables (6 integer), 19 equations, 12 slacks
Model:        20 variables, 19 constraints (7 equalities), 49 linear or quadratic nonzeros
Features:     mixed binary
Reference:    -49.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex9.1.6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=200) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(x[2] - x[0] - 2*x[1] == -10)
    m.Equation(x[0] - 2*x[1] + x[3] == 6)
    m.Equation(2*x[0] - x[1] + x[4] == 21)
    m.Equation(x[0] + 2*x[1] + x[5] == 38)
    m.Equation(2*x[1] - x[0] + x[6] == 18)
    m.Equation(x[7] - x[1] == 0)
    m.Equation(2*x[11] - 2*x[8] - 2*x[9] - x[10] + 2*x[12] - x[13] == -3)
    m.Equation(x[8] - 400*x[14] <= 0)
    m.Equation(x[9] - 400*x[15] <= 0)
    m.Equation(x[10] - 400*x[16] <= 0)
    m.Equation(x[11] - 400*x[17] <= 0)
    m.Equation(x[12] - 400*x[18] <= 0)
    m.Equation(x[13] - 400*x[19] <= 0)
    m.Equation(x[2] + 400*x[14] <= 400)
    m.Equation(x[3] + 400*x[15] <= 400)
    m.Equation(x[4] + 400*x[16] <= 400)
    m.Equation(x[5] + 400*x[17] <= 400)
    m.Equation(x[6] + 400*x[18] <= 400)
    m.Equation(x[7] + 400*x[19] <= 400)
    m.Minimize(-x[0] - 3*x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
