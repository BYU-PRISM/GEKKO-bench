"""ex1265a

Set:          X2, MINLPLib
Application:  Trim loss minimization problem
Type:         MINLP, minimize
Solver size:  79 variables (35 integer), 44 equations, 44 slacks
Model:        35 variables, 44 constraints (0 equalities), 171 linear or quadratic nonzeros
Features:     nonconvex; pure binary and integer; inequality constraints only; quadratic constraints
Reference:    10.3, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex1265a.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=5, integer=integer) for _ in range(25)]
    x.append(m.Var(0, lb=0, ub=15, integer=integer))
    x.append(m.Var(0, lb=0, ub=12, integer=integer))
    x.append(m.Var(0, lb=0, ub=9, integer=integer))
    x += [m.Var(0, lb=0, ub=6, integer=integer) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(5)]
    m.Equation(x[25]*x[0] + x[26]*x[1] + x[27]*x[2] + x[28]*x[3] + x[29]*x[4] >= 12)
    m.Equation(x[25]*x[5] + x[26]*x[6] + x[27]*x[7] + x[28]*x[8] + x[29]*x[9] >= 6)
    m.Equation(x[25]*x[10] + x[26]*x[11] + x[27]*x[12] + x[28]*x[13] + x[29]*x[14] >= 15)
    m.Equation(x[25]*x[15] + x[26]*x[16] + x[27]*x[17] + x[28]*x[18] + x[29]*x[19] >= 6)
    m.Equation(x[25]*x[20] + x[26]*x[21] + x[27]*x[22] + x[28]*x[23] + x[29]*x[24] >= 9)
    m.Equation(1800*x[30] - 330*x[0] - 360*x[5] - 370*x[10] - 415*x[15] - 435*x[20] <= 0)
    m.Equation(1800*x[31] - 330*x[1] - 360*x[6] - 370*x[11] - 415*x[16] - 435*x[21] <= 0)
    m.Equation(1800*x[32] - 330*x[2] - 360*x[7] - 370*x[12] - 415*x[17] - 435*x[22] <= 0)
    m.Equation(1800*x[33] - 330*x[3] - 360*x[8] - 370*x[13] - 415*x[18] - 435*x[23] <= 0)
    m.Equation(1800*x[34] - 330*x[4] - 360*x[9] - 370*x[14] - 415*x[19] - 435*x[24] <= 0)
    m.Equation(330*x[0] + 360*x[5] + 370*x[10] + 415*x[15] + 435*x[20] - 2000*x[30] <= 0)
    m.Equation(330*x[1] + 360*x[6] + 370*x[11] + 415*x[16] + 435*x[21] - 2000*x[31] <= 0)
    m.Equation(330*x[2] + 360*x[7] + 370*x[12] + 415*x[17] + 435*x[22] - 2000*x[32] <= 0)
    m.Equation(330*x[3] + 360*x[8] + 370*x[13] + 415*x[18] + 435*x[23] - 2000*x[33] <= 0)
    m.Equation(330*x[4] + 360*x[9] + 370*x[14] + 415*x[19] + 435*x[24] - 2000*x[34] <= 0)
    m.Equation(x[30] - x[0] - x[5] - x[10] - x[15] - x[20] <= 0)
    m.Equation(x[31] - x[1] - x[6] - x[11] - x[16] - x[21] <= 0)
    m.Equation(x[32] - x[2] - x[7] - x[12] - x[17] - x[22] <= 0)
    m.Equation(x[33] - x[3] - x[8] - x[13] - x[18] - x[23] <= 0)
    m.Equation(x[34] - x[4] - x[9] - x[14] - x[19] - x[24] <= 0)
    m.Equation(x[0] + x[5] + x[10] + x[15] + x[20] - 5*x[30] <= 0)
    m.Equation(x[1] + x[6] + x[11] + x[16] + x[21] - 5*x[31] <= 0)
    m.Equation(x[2] + x[7] + x[12] + x[17] + x[22] - 5*x[32] <= 0)
    m.Equation(x[3] + x[8] + x[13] + x[18] + x[23] - 5*x[33] <= 0)
    m.Equation(x[4] + x[9] + x[14] + x[19] + x[24] - 5*x[34] <= 0)
    m.Equation(x[30] - x[25] <= 0)
    m.Equation(x[31] - x[26] <= 0)
    m.Equation(x[32] - x[27] <= 0)
    m.Equation(x[33] - x[28] <= 0)
    m.Equation(x[34] - x[29] <= 0)
    m.Equation(x[25] - 15*x[30] <= 0)
    m.Equation(x[26] - 12*x[31] <= 0)
    m.Equation(x[27] - 9*x[32] <= 0)
    m.Equation(x[28] - 6*x[33] <= 0)
    m.Equation(x[29] - 6*x[34] <= 0)
    m.Equation(x[25] + x[26] + x[27] + x[28] + x[29] >= 10)
    m.Equation(x[31] - x[30] <= 0)
    m.Equation(x[32] - x[31] <= 0)
    m.Equation(x[33] - x[32] <= 0)
    m.Equation(x[34] - x[33] <= 0)
    m.Equation(x[26] - x[25] <= 0)
    m.Equation(x[27] - x[26] <= 0)
    m.Equation(x[28] - x[27] <= 0)
    m.Equation(x[29] - x[28] <= 0)
    m.Minimize(x[25] + x[26] + x[27] + x[28] + x[29] + 0.1*x[30] + 0.2*x[31] + 0.3*x[32] + 0.4*x[33] + 0.5*x[34])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
