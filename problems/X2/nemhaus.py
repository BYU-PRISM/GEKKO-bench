"""nemhaus

Set:          X2, MINLPLib
Application:  Job Scheduling
Type:         QP, minimize
Solver size:  5 variables (0 integer), 5 equations, 0 slacks
Model:        5 variables, 5 constraints (5 equalities), 5 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only
Reference:    31.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       nemhaus.nl
Also in:      N5/nemhaus
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(5)]
    m.Equation(x[0] == 1)
    m.Equation(x[1] == 1)
    m.Equation(x[2] == 1)
    m.Equation(x[3] == 1)
    m.Equation(x[4] == 1)
    m.Minimize(2*(x[0]*x[2]) + 4*(x[0]*x[3]) + 3*(x[0]*x[4]) + 6*(x[1]*x[2]) + 2*(x[1]*x[3]) + 3*(x[1]*x[4])
        + 5*(x[2]*x[3]) + 3*(x[2]*x[4]) + 3*(x[3]*x[4]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
