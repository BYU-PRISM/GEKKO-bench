"""prob06

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 2 slacks
Model:        2 variables, 2 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    1.177124344, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       prob06.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1, lb=1, ub=5.5) for _ in range(2)]
    m.Equation(0.25*x[0] - 0.0625*x[0]**2 - 0.0625*x[1]**2 + 0.5*x[1] <= 1)
    m.Equation(0.0714285714285714*x[0]**2 + 0.0714285714285714*x[1]**2 - 0.428571428571429*x[0]
        - 0.428571428571429*x[1] <= -1)
    m.Minimize(x[0])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
