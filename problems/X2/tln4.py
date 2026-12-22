"""tln4

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  48 variables (24 integer), 24 equations, 24 slacks
Model:        24 variables, 24 constraints (0 equalities), 72 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    8.3, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tln4.nl
Also in:      X5/trimlon4
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=12, integer=integer) for _ in range(4)]
    x += [m.Var(1, lb=0, ub=5, integer=integer) for _ in range(16)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(4)]
    m.Equation(-(x[0]*x[4]) - x[1]*x[5] - x[2]*x[6] - x[3]*x[7] <= -8)
    m.Equation(-(x[0]*x[8]) - x[1]*x[9] - x[2]*x[10] - x[3]*x[11] <= -7)
    m.Equation(-(x[0]*x[12]) - x[1]*x[13] - x[2]*x[14] - x[3]*x[15] <= -12)
    m.Equation(-(x[0]*x[16]) - x[1]*x[17] - x[2]*x[18] - x[3]*x[19] <= -11)
    m.Equation(330*x[4] + 360*x[8] + 385*x[12] + 415*x[16] <= 1900)
    m.Equation(330*x[5] + 360*x[9] + 385*x[13] + 415*x[17] <= 1900)
    m.Equation(330*x[6] + 360*x[10] + 385*x[14] + 415*x[18] <= 1900)
    m.Equation(330*x[7] + 360*x[11] + 385*x[15] + 415*x[19] <= 1900)
    m.Equation(-(330*x[4]) - 360*x[8] - 385*x[12] - 415*x[16] <= -1700)
    m.Equation(-(330*x[5]) - 360*x[9] - 385*x[13] - 415*x[17] <= -1700)
    m.Equation(-(330*x[6]) - 360*x[10] - 385*x[14] - 415*x[18] <= -1700)
    m.Equation(-(330*x[7]) - 360*x[11] - 385*x[15] - 415*x[19] <= -1700)
    m.Equation(x[4] + x[8] + x[12] + x[16] <= 5)
    m.Equation(x[5] + x[9] + x[13] + x[17] <= 5)
    m.Equation(x[6] + x[10] + x[14] + x[18] <= 5)
    m.Equation(x[7] + x[11] + x[15] + x[19] <= 5)
    m.Equation(x[20] - x[0] <= 0)
    m.Equation(x[21] - x[1] <= 0)
    m.Equation(x[22] - x[2] <= 0)
    m.Equation(x[23] - x[3] <= 0)
    m.Equation(x[0] - 12*x[20] <= 0)
    m.Equation(x[1] - 12*x[21] <= 0)
    m.Equation(x[2] - 12*x[22] <= 0)
    m.Equation(x[3] - 12*x[23] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + 0.1*x[20] + 0.2*x[21] + 0.3*x[22] + 0.4*x[23])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
