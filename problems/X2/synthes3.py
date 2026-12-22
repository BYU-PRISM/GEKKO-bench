"""synthes3

Set:          X2, MINLPLib
Application:  Synthesis of processing system
Type:         MINLP, minimize
Solver size:  38 variables (8 integer), 23 equations, 21 slacks
Model:        17 variables, 23 constraints (2 equalities), 78 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: exp log
Reference:    68.00974052, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       synthes3.nl
Also in:      X3/synthes3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x.append(m.Var(0, lb=0, ub=1))
    x += [m.Var(0, lb=0, ub=2) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=1))
    x.append(m.Var(0, lb=0, ub=3))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(8)]
    m.Equation(-x[7] - 1.5*m.log(x[4] + 1) - m.log(x[5] + 1) <= 0)
    m.Equation(-m.log(x[2] + x[3] + 1) <= 0)
    m.Equation(m.exp(x[0]) - 10*x[9] <= 1)
    m.Equation(m.exp(0.833333*x[1]) - 10*x[10] <= 1)
    m.Equation(x[2] - x[0] - x[1] + 2*x[3] + 0.8*x[4] + 0.8*x[5] - 0.5*x[6] - x[7] - 2*x[8] <= 0)
    m.Equation(2*x[3] - x[0] - x[1] + 0.8*x[4] + 0.8*x[5] - 2*x[6] - x[7] - 2*x[8] <= 0)
    m.Equation(2*x[6] - 2*x[3] - 0.8*x[4] - 0.8*x[5] + x[7] + 2*x[8] <= 0)
    m.Equation(x[7] - 0.8*x[4] - 0.8*x[5] <= 0)
    m.Equation(x[6] - x[3] + x[8] <= 0)
    m.Equation(1.5*x[7] - 0.4*x[4] - 0.4*x[5] <= 0)
    m.Equation(0.16*x[4] + 0.16*x[5] - 1.2*x[7] <= 0)
    m.Equation(x[2] - 0.8*x[3] <= 0)
    m.Equation(0.4*x[3] - x[2] <= 0)
    m.Equation(x[6] - 10*x[11] <= 0)
    m.Equation(0.8*x[4] + 0.8*x[5] - 10*x[12] <= 0)
    m.Equation(2*x[3] - 2*x[6] - 2*x[8] - 10*x[13] <= 0)
    m.Equation(x[4] - 10*x[14] <= 0)
    m.Equation(x[5] - 10*x[15] <= 0)
    m.Equation(x[2] + x[3] - 10*x[16] <= 0)
    m.Equation(x[9] + x[10] == 1)
    m.Equation(x[12] + x[13] <= 1)
    m.Equation(x[14] - x[12] + x[15] == 0)
    m.Equation(x[11] - x[16] <= 0)
    m.Minimize(15*x[7] - 40*x[6] - 35*x[8] + 5*x[9] + 8*x[10] + 6*x[11] + 10*x[12] + 6*x[13] + 7*x[14] + 4*x[15]
        + 5*x[16] + m.exp(x[0]) - 10*x[0] + m.exp(0.833333*x[1]) - 15*x[1] - 65*m.log(x[2] + x[3] + 1)
        + 15*x[2] + 80*x[3] - 90*m.log(x[4] + 1) + 25*x[4] - 80*m.log(x[5] + 1) + 35*x[5] + 120)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
