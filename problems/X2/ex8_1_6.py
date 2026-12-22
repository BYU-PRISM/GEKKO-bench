"""ex8_1_6

Set:          X2, MINLPLib
Application:  small nonconvex NLP
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; unconstrained; functions: division
Reference:    -10.0860015, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_1_6.nl
Also in:      N5/ex8_1_6
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    m.Minimize(-(1/((x[0] - 4)**2 + (x[1] - 4)**2 + 0.1)) - 1/((x[0] - 1)**2 + (x[1] - 1)**2 + 0.2)
        - 1/((x[0] - 8)**2 + (x[1] - 8)**2 + 0.2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
