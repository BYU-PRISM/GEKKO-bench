"""m3

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  67 variables (6 integer), 43 equations, 43 slacks
Model:        24 variables, 43 constraints (0 equalities), 150 linear or quadratic nonzeros
Features:     convex; mixed binary; inequality constraints only; nonlinear constraints; functions: division;
              fixed variables
Reference:    37.8, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       m3.nl
Also in:      X3/m3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(2, lb=2, ub=5.4772))
    x.append(m.Var(3, lb=3, ub=6.7081))
    x.append(m.Var(3.8, lb=3.8, ub=7.5498))
    x.append(m.Var(1.8258, lb=1.8258, ub=5))
    x.append(m.Var(2.2361, lb=2.2361, ub=5))
    x.append(m.Var(2.5166, lb=2.5166, ub=5))
    x += [m.Var(0) for _ in range(6)]
    x.append(m.Param(10))
    x.append(m.Param(5))
    x += [m.Var(0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(6)]
    m.Equation(10/x[0] - x[3] <= 0)
    m.Equation(10/x[3] - x[0] <= 0)
    m.Equation(15/x[1] - x[4] <= 0)
    m.Equation(15/x[4] - x[1] <= 0)
    m.Equation(19/x[2] - x[5] <= 0)
    m.Equation(19/x[5] - x[2] <= 0)
    m.Equation(x[14] - x[15] <= 0)
    m.Equation(0.5*x[0] - x[12] + x[14] <= 0)
    m.Equation(0.5*x[0] - x[14] <= 0)
    m.Equation(0.5*x[3] - x[13] + x[17] <= 0)
    m.Equation(0.5*x[3] - x[17] <= 0)
    m.Equation(0.5*x[1] - x[12] + x[15] <= 0)
    m.Equation(0.5*x[1] - x[15] <= 0)
    m.Equation(0.5*x[4] - x[13] + x[18] <= 0)
    m.Equation(0.5*x[4] - x[18] <= 0)
    m.Equation(0.5*x[2] - x[12] + x[16] <= 0)
    m.Equation(0.5*x[2] - x[16] <= 0)
    m.Equation(0.5*x[5] - x[13] + x[19] <= 0)
    m.Equation(0.5*x[5] - x[19] <= 0)
    m.Equation(x[14] - x[6] - x[15] <= 0)
    m.Equation(x[15] - x[6] - x[14] <= 0)
    m.Equation(x[17] - x[7] - x[18] <= 0)
    m.Equation(x[18] - x[7] - x[17] <= 0)
    m.Equation(0.5*x[0] + 0.5*x[1] - x[14] + x[15] - 10*x[20] - 10*x[21] <= 0)
    m.Equation(0.5*x[0] + 0.5*x[1] + x[14] - x[15] - 10*x[20] + 10*x[21] <= 10)
    m.Equation(0.5*x[3] + 0.5*x[4] - x[17] + x[18] + 5*x[20] - 5*x[21] <= 5)
    m.Equation(0.5*x[3] + 0.5*x[4] + x[17] - x[18] + 5*x[20] + 5*x[21] <= 10)
    m.Equation(x[14] - x[8] - x[16] <= 0)
    m.Equation(x[16] - x[8] - x[14] <= 0)
    m.Equation(x[17] - x[9] - x[19] <= 0)
    m.Equation(x[19] - x[9] - x[17] <= 0)
    m.Equation(0.5*x[0] + 0.5*x[2] - x[14] + x[16] - 10*x[22] - 10*x[23] <= 0)
    m.Equation(0.5*x[0] + 0.5*x[2] + x[14] - x[16] - 10*x[22] + 10*x[23] <= 10)
    m.Equation(0.5*x[3] + 0.5*x[5] - x[17] + x[19] + 5*x[22] - 5*x[23] <= 5)
    m.Equation(0.5*x[3] + 0.5*x[5] + x[17] - x[19] + 5*x[22] + 5*x[23] <= 10)
    m.Equation(x[15] - x[10] - x[16] <= 0)
    m.Equation(x[16] - x[10] - x[15] <= 0)
    m.Equation(x[18] - x[11] - x[19] <= 0)
    m.Equation(x[19] - x[11] - x[18] <= 0)
    m.Equation(0.5*x[1] + 0.5*x[2] - x[15] + x[16] - 10*x[24] - 10*x[25] <= 0)
    m.Equation(0.5*x[1] + 0.5*x[2] + x[15] - x[16] - 10*x[24] + 10*x[25] <= 10)
    m.Equation(0.5*x[4] + 0.5*x[5] - x[18] + x[19] + 5*x[24] - 5*x[25] <= 5)
    m.Equation(0.5*x[4] + 0.5*x[5] + x[18] - x[19] + 5*x[24] + 5*x[25] <= 10)
    m.Minimize(6*x[8] + 6*x[9] + 6*x[10] + 6*x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
