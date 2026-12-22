"""ex9_1_3

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  bilevel program written with its optimality conditions
Type:         LP, minimize
Solver size:  41 variables (0 integer), 27 equations, 12 slacks
Model:        29 variables, 27 constraints (15 equalities), 73 linear or quadratic nonzeros
Reference:    -58.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex9_1_3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-200, ub=200) for _ in range(3)]
    x += [m.Var(0, lb=0) for _ in range(8)]
    x += [m.Var(0, lb=0, ub=200) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(6)]
    m.Equation(x[6] - x[5] + x[7] + x[8] == 1)
    m.Equation(2*x[3] - x[5] + 2*x[6] - 0.5*x[7] + x[9] == 1)
    m.Equation(2*x[4] + 2*x[5] - x[6] - 0.5*x[7] + x[10] == 1)
    m.Equation(x[11] - x[5] == 0)
    m.Equation(x[12] - x[6] == 0)
    m.Equation(x[13] - x[7] == 0)
    m.Equation(x[14] - x[8] == 0)
    m.Equation(x[15] - x[9] == 0)
    m.Equation(x[16] - x[10] == 0)
    m.Equation(2*x[2] - x[0] - x[1] - x[17] == -1)
    m.Equation(x[0] + 2*x[1] - x[2] - x[18] == -1)
    m.Equation(x[0] - 0.5*x[1] - 0.5*x[2] - x[19] == -2)
    m.Equation(x[0] - x[20] == 0)
    m.Equation(x[1] - x[21] == 0)
    m.Equation(x[2] - x[22] == 0)
    m.Equation(x[17] - 400*x[23] <= 0)
    m.Equation(x[18] - 400*x[24] <= 0)
    m.Equation(x[19] - 400*x[25] <= 0)
    m.Equation(x[20] - 400*x[26] <= 0)
    m.Equation(x[21] - 400*x[27] <= 0)
    m.Equation(x[22] - 400*x[28] <= 0)
    m.Equation(x[11] + 400*x[23] <= 400)
    m.Equation(x[12] + 400*x[24] <= 400)
    m.Equation(x[13] + 400*x[25] <= 400)
    m.Equation(x[14] + 400*x[26] <= 400)
    m.Equation(x[15] + 400*x[27] <= 400)
    m.Equation(x[16] + 400*x[28] <= 400)
    m.Minimize(4*x[5] - 8*x[3] - 4*x[4] - 40*x[6] - 4*x[7])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
