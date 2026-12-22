"""st_e07

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 7 equations, 2 slacks
Model:        10 variables, 7 constraints (5 equalities), 24 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -400.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e07.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=200))
    x.append(m.Var(1, lb=1, ub=3))
    x += [m.Var(0, lb=0, ub=300) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=300))
    x.append(m.Var(0, lb=0, ub=100))
    x += [m.Var(0, lb=0, ub=200) for _ in range(2)]
    m.Equation(2*x[7] - 2.5*x[5] + x[2]*x[0] <= 0)
    m.Equation(2*x[8] - 1.5*x[9] + x[2]*x[1] <= 0)
    m.Equation(3*x[3] + x[4] - x[2]*(x[0] + x[1]) == 0)
    m.Equation(x[3] - x[0] - x[1] + x[4] == 0)
    m.Equation(x[0] - x[5] + x[7] == 0)
    m.Equation(x[1] + x[8] - x[9] == 0)
    m.Equation(x[7] - x[6] + x[8] == 0)
    m.Minimize(6*x[3] + 16*x[4] - 9*x[5] + 10*x[6] - 15*x[9])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
