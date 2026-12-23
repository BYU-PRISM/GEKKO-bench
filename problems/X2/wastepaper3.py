"""wastepaper3

Set:          X2, MINLPLib
Application:  Waste paper treatment
Type:         MINLP, minimize
Solver size:  53 variables (27 integer), 30 equations, 1 slack
Model:        52 variables, 30 constraints (29 equalities), 69 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: powers
Reference:    0.01891836798, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       wastepaper3.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0.1, lb=0.1, ub=0.9) for _ in range(3)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(18)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    x += [m.Var(0, lb=0, ub=10) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(3)]
    m.Equation(x[0]**0.29*x[4] - x[5] == 0)
    m.Equation(x[1]**0.13*x[7] - x[8] == 0)
    m.Equation(x[2]**0.06*x[10] - x[11] == 0)
    m.Equation(x[0]**0.74*x[13] - x[14] == 0)
    m.Equation(x[1]**0.79*x[16] - x[17] == 0)
    m.Equation(x[2]**0.71*x[19] - x[20] == 0)
    m.Equation(0.675*x[49] - x[4] + x[21]*x[3] + x[24]*x[5] + x[27]*x[6] + x[30]*x[8] + x[33]*x[9] + x[36]*x[11] == 0)
    m.Equation(0.675*x[50] - x[7] + x[22]*x[3] + x[25]*x[5] + x[28]*x[6] + x[31]*x[8] + x[34]*x[9] + x[37]*x[11] == 0)
    m.Equation(0.675*x[51] - x[10] + x[23]*x[3] + x[26]*x[5] + x[29]*x[6] + x[32]*x[8] + x[35]*x[9] + x[38]*x[11] == 0)
    m.Equation(0.649*x[49] - x[13] + x[21]*x[12] + x[24]*x[14] + x[27]*x[15] + x[30]*x[17] + x[33]*x[18] + x[36]*x[20] == 0)
    m.Equation(0.649*x[50] - x[16] + x[22]*x[12] + x[25]*x[14] + x[28]*x[15] + x[31]*x[17] + x[34]*x[18] + x[37]*x[20] == 0)
    m.Equation(0.649*x[51] - x[19] + x[23]*x[12] + x[26]*x[14] + x[29]*x[15] + x[32]*x[17] + x[35]*x[18] + x[38]*x[20] == 0)
    m.Equation(x[39]*x[3] - x[45] + x[40]*x[6] + x[41]*x[9] == 0)
    m.Equation(x[39]*x[12] - x[47] + x[40]*x[15] + x[41]*x[18] == 0)
    m.Equation(x[42]*x[5] - x[46] + x[43]*x[8] + x[44]*x[11] == 0)
    m.Equation(x[42]*x[14] - x[48] + x[43]*x[17] + x[44]*x[20] == 0)
    m.Equation(x[45] <= 0.0675)
    m.Equation(x[3] - x[4] + x[5] == 0)
    m.Equation(x[6] - x[7] + x[8] == 0)
    m.Equation(x[9] - x[10] + x[11] == 0)
    m.Equation(x[12] - x[13] + x[14] == 0)
    m.Equation(x[15] - x[16] + x[17] == 0)
    m.Equation(x[18] - x[19] + x[20] == 0)
    m.Equation(x[21] + x[22] + x[23] + x[39] == 1)
    m.Equation(x[27] + x[28] + x[29] + x[40] == 1)
    m.Equation(x[33] + x[34] + x[35] + x[41] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[42] == 1)
    m.Equation(x[30] + x[31] + x[32] + x[43] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[44] == 1)
    m.Equation(x[49] + x[50] + x[51] == 1)
    m.Minimize(x[48])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
