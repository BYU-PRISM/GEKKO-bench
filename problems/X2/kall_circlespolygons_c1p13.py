"""kall_circlespolygons_c1p13

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  55 variables (0 integer), 48 equations, 12 slacks
Model:        43 variables, 48 constraints (36 equalities), 114 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.3396018366, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       kall_circlespolygons_c1p13.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=-1, ub=1) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=3.90512483795333) for _ in range(4)]
    x += [m.Var(0, lb=-3.90512483795333, ub=3.90512483795333) for _ in range(5)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(4)]
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0.25, lb=0.25, ub=7.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x += [m.Var(0, lb=-3.90512483795333, ub=3.90512483795333) for _ in range(10)]
    x.append(m.Var(0.5, lb=0.5, ub=2.5))
    x.append(m.Var(0.5, lb=0.5, ub=2))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0, lb=0, ub=7.5))
    m.Equation(x[17] - x[15]*x[16] == 0)
    m.Equation(x[0]*x[0] + x[1]*x[1] == 1)
    m.Equation(x[11]*x[11] + x[12]*x[12] == 1)
    m.Equation(x[18] + x[20] - x[32] + x[11]*x[6] == 0)
    m.Equation(x[19] + x[21] - x[33] + x[12]*x[6] == 0)
    m.Equation(x[18] + x[22] - x[34] + x[11]*x[7] == 0)
    m.Equation(x[19] + x[23] - x[35] + x[12]*x[7] == 0)
    m.Equation(x[18] + x[24] - x[36] + x[11]*x[8] == 0)
    m.Equation(x[19] + x[25] - x[37] + x[12]*x[8] == 0)
    m.Equation(x[18] + x[26] - x[38] + x[11]*x[9] == 0)
    m.Equation(x[19] + x[27] - x[39] + x[12]*x[9] == 0)
    m.Equation(x[18] + x[28] - x[30] + x[11]*x[10] == 0)
    m.Equation(x[19] + x[29] - x[31] + x[12]*x[10] == 0)
    m.Equation(x[20] - x[2]*x[13] == 0)
    m.Equation(x[21] - x[2]*x[14] == 0)
    m.Equation(x[22] - x[3]*x[13] == 0)
    m.Equation(x[23] - x[3]*x[14] == 0)
    m.Equation(x[24] - x[4]*x[13] == 0)
    m.Equation(x[25] - x[4]*x[14] == 0)
    m.Equation(x[26] - x[5]*x[13] == 0)
    m.Equation(x[27] - x[5]*x[14] == 0)
    m.Equation(x[42] - x[17] == -1.16039816339745)
    m.Equation(x[30] - x[15] <= -0.5)
    m.Equation(x[31] - x[16] <= -0.5)
    m.Equation(x[40] - 0.25*x[32] - 0.25*x[34] - 0.25*x[36] - 0.25*x[38] == 0)
    m.Equation(x[41] - 0.25*x[33] - 0.25*x[35] - 0.25*x[37] - 0.25*x[39] == 0)
    m.Equation(x[32] - x[15] <= 0)
    m.Equation(x[33] - x[16] <= 0)
    m.Equation(x[34] - x[15] <= 0)
    m.Equation(x[35] - x[16] <= 0)
    m.Equation(x[36] - x[15] <= 0)
    m.Equation(x[37] - x[16] <= 0)
    m.Equation(x[38] - x[15] <= 0)
    m.Equation(x[39] - x[16] <= 0)
    m.Equation(0.25*x[0] + 0.375*x[1] + x[32] - x[40] == 0)
    m.Equation(0.375*x[1] - 0.25*x[0] + x[34] - x[40] == 0)
    m.Equation(x[36] - 0.25*x[0] - 0.375*x[1] - x[40] == 0)
    m.Equation(0.25*x[0] - 0.375*x[1] + x[38] - x[40] == 0)
    m.Equation(0.25*x[1] - 0.375*x[0] + x[33] - x[41] == 0)
    m.Equation(x[35] - 0.375*x[0] - 0.25*x[1] - x[41] == 0)
    m.Equation(0.375*x[0] - 0.25*x[1] + x[37] - x[41] == 0)
    m.Equation(0.375*x[0] + 0.25*x[1] + x[39] - x[41] == 0)
    m.Equation(x[13] - x[12] == 0)
    m.Equation(x[11] + x[14] == 0)
    m.Equation(0.5*x[13] + x[28] == 0)
    m.Equation(0.5*x[14] + x[29] == 0)
    m.Equation(x[30] <= 1.5)
    m.Equation(x[31] <= 1.25)
    m.Minimize(x[42])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
