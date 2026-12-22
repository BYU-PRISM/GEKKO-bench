"""st_e18

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 4 equations, 4 slacks
Model:        2 variables, 4 constraints (0 equalities), 6 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -2.828427125, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_e18.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-2, ub=2) for _ in range(2)]
    m.Equation(-x[0]**2 - x[1]**2 <= -1)
    m.Equation(x[0]**2 + x[1]**2 <= 4)
    m.Equation(x[1] - x[0] <= 1)
    m.Equation(x[0] - x[1] <= 1)
    m.Minimize(x[0] + x[1])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
