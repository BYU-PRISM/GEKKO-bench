"""kall_circlesrectangles_c1r13

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  61 variables (0 integer), 52 equations, 12 slacks
Model:        49 variables, 52 constraints (40 equalities), 106 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    0.2146018366, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       kall_circlesrectangles_c1r13.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=3.90512483795333) for _ in range(4)]
    x += [m.Var(0, lb=-3.90512483795333, ub=3.90512483795333) for _ in range(5)]
    x += [m.Var(0, lb=-1, ub=1) for _ in range(5)]
    x.append(m.Var(0, lb=-1.5, ub=1.5))
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=-1.5, ub=1.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x.append(m.Var(0.25, lb=0.25, ub=7.5))
    x.append(m.Var(0, lb=0, ub=3))
    x.append(m.Var(0, lb=0, ub=2.5))
    x += [m.Var(0, lb=-3.90512483795333, ub=3.90512483795333) for _ in range(10)]
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=-1.5, ub=1.5))
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=-1.5, ub=1.5))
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
    m.Equation(x[19] - x[17]*x[18] == 0)
    m.Equation(x[13]*x[15] + x[14]*x[16] == 0)
    m.Equation(x[13]*x[13] + x[14]*x[14] == 2.25)
    m.Equation(x[15]*x[15] + x[16]*x[16] == 1)
    m.Equation(x[9]*x[9] + x[10]*x[10] == 1)
    m.Equation(x[20] + x[22] - x[38] + x[9]*x[4] == 0)
    m.Equation(x[21] + x[23] - x[39] + x[10]*x[4] == 0)
    m.Equation(x[20] + x[24] - x[40] + x[9]*x[5] == 0)
    m.Equation(x[21] + x[25] - x[41] + x[10]*x[5] == 0)
    m.Equation(x[20] + x[26] - x[42] + x[9]*x[6] == 0)
    m.Equation(x[21] + x[27] - x[43] + x[10]*x[6] == 0)
    m.Equation(x[20] + x[28] - x[44] + x[9]*x[7] == 0)
    m.Equation(x[21] + x[29] - x[45] + x[10]*x[7] == 0)
    m.Equation(x[20] + x[30] - x[36] + x[9]*x[8] == 0)
    m.Equation(x[21] + x[31] - x[37] + x[10]*x[8] == 0)
    m.Equation(x[22] - x[0]*x[11] == 0)
    m.Equation(x[23] - x[0]*x[12] == 0)
    m.Equation(x[24] - x[1]*x[11] == 0)
    m.Equation(x[25] - x[1]*x[12] == 0)
    m.Equation(x[26] - x[2]*x[11] == 0)
    m.Equation(x[27] - x[2]*x[12] == 0)
    m.Equation(x[28] - x[3]*x[11] == 0)
    m.Equation(x[29] - x[3]*x[12] == 0)
    m.Equation(x[48] - x[19] == -2.28539816339745)
    m.Equation(x[36] - x[17] <= -0.5)
    m.Equation(x[37] - x[18] <= -0.5)
    m.Equation(x[38] - x[17] <= 0)
    m.Equation(x[39] - x[18] <= 0)
    m.Equation(x[40] - x[17] <= 0)
    m.Equation(x[41] - x[18] <= 0)
    m.Equation(x[42] - x[17] <= 0)
    m.Equation(x[43] - x[18] <= 0)
    m.Equation(x[44] - x[17] <= 0)
    m.Equation(x[45] - x[18] <= 0)
    m.Equation(x[13] + x[38] - x[40] == 0)
    m.Equation(x[14] + x[39] - x[41] == 0)
    m.Equation(x[15] + x[40] - x[42] == 0)
    m.Equation(x[16] + x[41] - x[43] == 0)
    m.Equation(x[32] + x[42] - x[44] == 0)
    m.Equation(x[33] + x[43] - x[45] == 0)
    m.Equation(x[34] - x[38] + 2*x[44] - x[46] == 0)
    m.Equation(x[35] - x[39] + 2*x[45] - x[47] == 0)
    m.Equation(x[13] + x[32] == 0)
    m.Equation(x[14] + x[33] == 0)
    m.Equation(x[15] + x[34] == 0)
    m.Equation(x[16] + x[35] == 0)
    m.Equation(x[11] - x[10] == 0)
    m.Equation(x[9] + x[12] == 0)
    m.Equation(0.5*x[11] + x[30] == 0)
    m.Equation(0.5*x[12] + x[31] == 0)
    m.Equation(x[36] <= 1.5)
    m.Equation(x[37] <= 1.25)
    m.Minimize(x[48])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
