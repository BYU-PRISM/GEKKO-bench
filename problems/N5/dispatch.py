"""dispatch

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  economic load dispatch with losses
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 1 slack
Model:        4 variables, 2 constraints (1 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    3155.28791417, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       dispatch.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(50, lb=50, ub=200))
    x.append(m.Var(37.5, lb=37.5, ub=150))
    x.append(m.Var(45, lb=45, ub=180))
    x.append(m.Var(0))
    m.Equation(0.000766*x[0] + 3.42e-05*x[1] - 0.000189*x[2] + x[3] - 0.000676*(x[0]*x[0]) - 9.53e-05*(x[0]*x[1])
        + 5.07e-05*(x[0]*x[2]) - 9.53e-05*(x[1]*x[0]) - 0.000521*(x[1]*x[1])
        - 9.010000000000001e-05*(x[1]*x[2]) + 5.07e-05*(x[2]*x[0]) - 9.010000000000001e-05*(x[2]*x[1])
        - 0.000294*(x[2]*x[2]) == 0.040357)
    m.Equation(x[0] + x[1] + x[2] - x[3] >= 210)
    m.Minimize(11.669*x[0] + 10.333*x[1] + 10.833*x[2] + 0.00533*x[0]**2 + 0.00889*x[1]**2 + 0.00741*x[2]**2 + 653.1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
