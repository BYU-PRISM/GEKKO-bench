"""synthes2

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, minimize
Solver size:  24 variables (5 integer), 14 equations, 13 slacks
Model:        11 variables, 14 constraints (1 equalities), 40 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: exp log
Reference:    73.03531253, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       synthes2.nl
Also in:      X3/synthes2
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=2))
    x.append(m.Var(0, lb=0, ub=3))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    m.Equation(-m.log(x[2] + x[3] + 1) <= 0)
    m.Equation(m.exp(x[0]) - 10*x[6] <= 1)
    m.Equation(m.exp(0.833333*x[1]) - 10*x[7] <= 1)
    m.Equation(1.25*x[4] - 10*x[8] <= 0)
    m.Equation(x[2] + x[3] - 10*x[9] <= 0)
    m.Equation(2*x[5] - 2*x[4] - 10*x[10] <= 0)
    m.Equation(x[2] - x[0] - x[1] - 2*x[4] + 2*x[5] <= 0)
    m.Equation(x[2] - x[0] - x[1] - 0.75*x[4] + 2*x[5] <= 0)
    m.Equation(x[4] - x[5] <= 0)
    m.Equation(2*x[4] - x[2] - 2*x[5] <= 0)
    m.Equation(x[3] - 0.5*x[2] <= 0)
    m.Equation(-(0.2*x[2]) - x[3] <= 0)
    m.Equation(x[6] + x[7] == 1)
    m.Equation(x[9] + x[10] <= 1)
    m.Minimize(5*x[6] - 15*x[4] - 20*x[5] + 8*x[7] + 6*x[8] + 10*x[9] + 6*x[10] + m.exp(x[0]) - 10*x[0]
        + m.exp(0.833333*x[1]) - 15*x[1] - 60*m.log(x[2] + x[3] + 1) + 15*x[2] + 5*x[3] + 140)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
