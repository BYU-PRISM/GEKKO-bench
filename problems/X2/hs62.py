"""hs62

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 1 equation, 0 slacks
Model:        3 variables, 1 constraint (1 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; functions: log division
Reference:    -26272.54101, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       hs62.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(3)]
    m.Equation(20*(x[0] + x[1] + x[2] - 1)**2 == 0)
    m.Minimize(-(32.174*(255*m.log((x[0] + x[1] + x[2] + 0.03)/(0.09*x[0] + x[1] + x[2] + 0.03))
        + 280*m.log((x[1] + x[2] + 0.03)/(0.07*x[1] + x[2] + 0.03))
        + 290*m.log((x[2] + 0.03)/(0.13*x[2] + 0.03)))))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
