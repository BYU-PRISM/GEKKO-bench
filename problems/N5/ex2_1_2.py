"""ex2_1_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  8 variables (0 integer), 2 equations, 2 slacks
Model:        6 variables, 2 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -213.000000001, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex2_1_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(1, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(1, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(20, lb=0))
    m.Equation(6*x[0] + 3*x[1] + 3*x[2] + 2*x[3] + x[4] <= 6.5)
    m.Equation(10*x[0] + 10*x[2] + x[5] <= 20)
    m.Minimize(-(10.5*x[0]) - 7.5*x[1] - 3.5*x[2] - 2.5*x[3] - 1.5*x[4] - 10*x[5] - 0.5*(x[0]*x[0]) - 0.5*(x[1]*x[1])
        - 0.5*(x[2]*x[2]) - 0.5*(x[3]*x[3]) - 0.5*(x[4]*x[4]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
