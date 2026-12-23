"""ex9_2_6

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  bilevel program written with its optimality conditions
Type:         NLP, minimize
Solver size:  16 variables (0 integer), 12 equations, 0 slacks
Model:        16 variables, 12 constraints (12 equalities), 18 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    -1.00000000998, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex9_2_6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=200) for _ in range(12)]
    x += [m.Var(0, lb=0) for _ in range(4)]
    m.Equation(x[0]*x[6] == 0)
    m.Equation(x[1]*x[7] == 0)
    m.Equation(x[2]*x[8] == 0)
    m.Equation(x[3]*x[9] == 0)
    m.Equation(x[4]*x[10] == 0)
    m.Equation(x[5]*x[11] == 0)
    m.Equation(x[0] - x[14] == -0.5)
    m.Equation(x[1] - x[15] == -0.5)
    m.Equation(x[2] + x[14] == 1.5)
    m.Equation(x[3] + x[15] == 1.5)
    m.Equation(x[8] - x[6] - 2*x[12] + 2*x[14] == 0)
    m.Equation(x[9] - x[7] - 2*x[13] + 2*x[15] == 0)
    m.Minimize(x[12]*x[12] - 2*x[12] - 2*x[13] + x[13]*x[13] + x[14]*x[14] + x[15]*x[15])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
