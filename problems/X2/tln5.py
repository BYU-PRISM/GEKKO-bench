"""tln5

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  65 variables (35 integer), 30 equations, 30 slacks
Model:        35 variables, 30 constraints (0 equalities), 105 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    10.3, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       tln5.nl
Also in:      X5/trimlon5
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(1, lb=0, ub=15, integer=integer) for _ in range(5)]
    x += [m.Var(1, lb=0, ub=5, integer=integer) for _ in range(25)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    m.Equation(-(x[0]*x[5]) - x[1]*x[6] - x[2]*x[7] - x[3]*x[8] - x[4]*x[9] <= -12)
    m.Equation(-(x[0]*x[10]) - x[1]*x[11] - x[2]*x[12] - x[3]*x[13] - x[4]*x[14] <= -6)
    m.Equation(-(x[0]*x[15]) - x[1]*x[16] - x[2]*x[17] - x[3]*x[18] - x[4]*x[19] <= -15)
    m.Equation(-(x[0]*x[20]) - x[1]*x[21] - x[2]*x[22] - x[3]*x[23] - x[4]*x[24] <= -6)
    m.Equation(-(x[0]*x[25]) - x[1]*x[26] - x[2]*x[27] - x[3]*x[28] - x[4]*x[29] <= -9)
    m.Equation(330*x[5] + 360*x[10] + 370*x[15] + 415*x[20] + 435*x[25] <= 2000)
    m.Equation(330*x[6] + 360*x[11] + 370*x[16] + 415*x[21] + 435*x[26] <= 2000)
    m.Equation(330*x[7] + 360*x[12] + 370*x[17] + 415*x[22] + 435*x[27] <= 2000)
    m.Equation(330*x[8] + 360*x[13] + 370*x[18] + 415*x[23] + 435*x[28] <= 2000)
    m.Equation(330*x[9] + 360*x[14] + 370*x[19] + 415*x[24] + 435*x[29] <= 2000)
    m.Equation(-(330*x[5]) - 360*x[10] - 370*x[15] - 415*x[20] - 435*x[25] <= -1800)
    m.Equation(-(330*x[6]) - 360*x[11] - 370*x[16] - 415*x[21] - 435*x[26] <= -1800)
    m.Equation(-(330*x[7]) - 360*x[12] - 370*x[17] - 415*x[22] - 435*x[27] <= -1800)
    m.Equation(-(330*x[8]) - 360*x[13] - 370*x[18] - 415*x[23] - 435*x[28] <= -1800)
    m.Equation(-(330*x[9]) - 360*x[14] - 370*x[19] - 415*x[24] - 435*x[29] <= -1800)
    m.Equation(x[5] + x[10] + x[15] + x[20] + x[25] <= 5)
    m.Equation(x[6] + x[11] + x[16] + x[21] + x[26] <= 5)
    m.Equation(x[7] + x[12] + x[17] + x[22] + x[27] <= 5)
    m.Equation(x[8] + x[13] + x[18] + x[23] + x[28] <= 5)
    m.Equation(x[9] + x[14] + x[19] + x[24] + x[29] <= 5)
    m.Equation(x[30] - x[0] <= 0)
    m.Equation(x[31] - x[1] <= 0)
    m.Equation(x[32] - x[2] <= 0)
    m.Equation(x[33] - x[3] <= 0)
    m.Equation(x[34] - x[4] <= 0)
    m.Equation(x[0] - 15*x[30] <= 0)
    m.Equation(x[1] - 15*x[31] <= 0)
    m.Equation(x[2] - 15*x[32] <= 0)
    m.Equation(x[3] - 15*x[33] <= 0)
    m.Equation(x[4] - 15*x[34] <= 0)
    m.Minimize(x[0] + x[1] + x[2] + x[3] + x[4] + 0.1*x[30] + 0.2*x[31] + 0.3*x[32] + 0.4*x[33] + 0.5*x[34])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
