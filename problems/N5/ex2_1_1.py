"""ex2_1_1

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  concave or indefinite QP (Floudas and Pardalos test set)
Type:         QP, minimize
Solver size:  6 variables (0 integer), 1 equation, 1 slack
Model:        5 variables, 1 constraint (0 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -17.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex2_1_1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=0, ub=1) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(1, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=1))
    m.Equation(20*x[0] + 12*x[1] + 11*x[2] + 7*x[3] + 4*x[4] <= 40)
    m.Minimize(42*x[0] + 44*x[1] + 45*x[2] + 47*x[3] + 47.5*x[4] - 50*(x[0]*x[0]) - 50*(x[1]*x[1]) - 50*(x[2]*x[2])
        - 50*(x[3]*x[3]) - 50*(x[4]*x[4]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
