"""synthes1

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, minimize
Solver size:  12 variables (3 integer), 6 equations, 6 slacks
Model:        6 variables, 6 constraints (0 equalities), 16 linear or quadratic nonzeros
Features:     convex; mixed binary; inequality constraints only; nonlinear constraints; functions: log
Reference:    6.00975909, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       synthes1.nl
Also in:      X1/synthes1, X3/synthes1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(0.8*m.log(x[1] + 1) - 0.8*x[2] + 0.96*m.log(x[0] - x[1] + 1) >= 0)
    m.Equation(m.log(x[1] + 1) - x[2] - 2*x[5] + 1.2*m.log(x[0] - x[1] + 1) >= -2)
    m.Equation(x[1] - x[0] <= 0)
    m.Equation(x[1] - 2*x[3] <= 0)
    m.Equation(x[0] - x[1] - 2*x[4] <= 0)
    m.Equation(x[3] + x[4] <= 1)
    m.Minimize(5*x[3] - 7*x[2] + 6*x[4] + 8*x[5] - 18*m.log(x[1] + 1) - 19.2*m.log(x[0] - x[1] + 1) + 10*x[0] + 10)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
