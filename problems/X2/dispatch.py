"""dispatch

Set:          X2, MINLPLib
Application:  Unit Commitment
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 2 equations, 1 slack
Model:        4 variables, 2 constraints (1 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    3155.287927, best known (MINLPLib metadata)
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
    m.Equation(x[3]
        - 0.01*(0.0676*(x[0]*x[0]) + 0.00953*(x[0]*x[1]) - 0.00507*(x[0]*x[2]) + 0.00953*(x[1]*x[0])
        + 0.0521*(x[1]*x[1]) + 0.00901*(x[1]*x[2]) - 0.00507*(x[2]*x[0]) + 0.00901*(x[2]*x[1])
        + 0.0294*(x[2]*x[2]))
        + 0.000766*x[0] + 3.42e-05*x[1] - 0.000189*x[2] == 0.040357)
    m.Equation(x[0] + x[1] + x[2] - x[3] >= 210)
    m.Minimize(0.00533*x[0]**2 + 11.669*x[0] + 0.00889*x[1]**2 + 10.333*x[1] + 0.00741*x[2]**2 + 10.833*x[2] + 653.1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
