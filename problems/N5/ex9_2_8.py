"""ex9_2_8

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  bilevel program written with its optimality conditions
Type:         QP, minimize
Solver size:  4 variables (0 integer), 5 equations, 0 slacks
Model:        4 variables, 5 constraints (5 equalities), 9 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; fixed variables
Reference:    1.5, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex9_2_8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=20) for _ in range(2)]
    x += [m.Param(0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0))
    m.Equation(x[2]*x[0] == 0)
    m.Equation(x[3]*x[1] == 0)
    m.Equation(x[0] - x[5] == 0)
    m.Equation(x[1] + x[5] == 1)
    m.Equation(x[3] - x[2] + 4*x[4] == 1)
    m.Minimize(2*x[4] + 3*x[5] - 4*(x[4]*x[5]) + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
