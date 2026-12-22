"""clay0204m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  132 variables (32 integer), 90 equations, 80 slacks
Model:        52 variables, 90 constraints (10 equalities), 220 linear or quadratic nonzeros
Features:     convex; mixed binary; quadratic constraints
Reference:    6545.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       clay0204m.nl
Also in:      X3/clay0204m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(11.5, lb=11.5, ub=57.5))
    x.append(m.Var(12.5, lb=12.5, ub=56.5))
    x.append(m.Var(10.5, lb=10.5, ub=58.5))
    x.append(m.Var(10, lb=10, ub=59))
    x.append(m.Var(7, lb=7, ub=87))
    x.append(m.Var(6.5, lb=6.5, ub=87.5))
    x += [m.Var(5.5, lb=5.5, ub=88.5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(32)]
    m.Equation(7964*x[44] + (x[0] - 17.5)**2 + (x[4] - 7)**2 <= 8000)
    m.Equation(7808*x[45] + (x[1] - 18.5)**2 + (x[5] - 7.5)**2 <= 7844)
    m.Equation(8128*x[46] + (x[2] - 16.5)**2 + (x[6] - 8.5)**2 <= 8164)
    m.Equation(8213*x[47] + (x[3] - 16)**2 + (x[7] - 8.5)**2 <= 8249)
    m.Equation(6481*x[48] + (x[0] - 52.5)**2 + (x[4] - 77)**2 <= 6581)
    m.Equation(6622*x[49] + (x[1] - 53.5)**2 + (x[5] - 77.5)**2 <= 6722)
    m.Equation(6951.25*x[50] + (x[2] - 51.5)**2 + (x[6] - 78.5)**2 <= 7051.25)
    m.Equation(6910*x[51] + (x[3] - 51)**2 + (x[7] - 78.5)**2 <= 7010)
    m.Equation(7040*x[44] + (x[0] - 17.5)**2 + (x[4] - 13)**2 <= 7076)
    m.Equation(7033*x[45] + (x[1] - 18.5)**2 + (x[5] - 12.5)**2 <= 7069)
    m.Equation(7657*x[46] + (x[2] - 16.5)**2 + (x[6] - 11.5)**2 <= 7693)
    m.Equation(7742*x[47] + (x[3] - 16)**2 + (x[7] - 11.5)**2 <= 7778)
    m.Equation(7357*x[48] + (x[0] - 52.5)**2 + (x[4] - 83)**2 <= 7457)
    m.Equation(7357*x[49] + (x[1] - 53.5)**2 + (x[5] - 82.5)**2 <= 7457)
    m.Equation(7398.25*x[50] + (x[2] - 51.5)**2 + (x[6] - 81.5)**2 <= 7498.25)
    m.Equation(7357*x[51] + (x[3] - 51)**2 + (x[7] - 81.5)**2 <= 7457)
    m.Equation(8389*x[44] + (x[0] - 12.5)**2 + (x[4] - 7)**2 <= 8425)
    m.Equation(8389*x[45] + (x[1] - 11.5)**2 + (x[5] - 7.5)**2 <= 8425)
    m.Equation(8389*x[46] + (x[2] - 13.5)**2 + (x[6] - 8.5)**2 <= 8425)
    m.Equation(8389*x[47] + (x[3] - 14)**2 + (x[7] - 8.5)**2 <= 8425)
    m.Equation(6096*x[48] + (x[0] - 47.5)**2 + (x[4] - 77)**2 <= 6196)
    m.Equation(6097*x[49] + (x[1] - 46.5)**2 + (x[5] - 77.5)**2 <= 6197)
    m.Equation(6711.25*x[50] + (x[2] - 48.5)**2 + (x[6] - 78.5)**2 <= 6811.25)
    m.Equation(6750*x[51] + (x[3] - 49)**2 + (x[7] - 78.5)**2 <= 6850)
    m.Equation(7465*x[44] + (x[0] - 12.5)**2 + (x[4] - 13)**2 <= 7501)
    m.Equation(7614*x[45] + (x[1] - 11.5)**2 + (x[5] - 12.5)**2 <= 7650)
    m.Equation(7918*x[46] + (x[2] - 13.5)**2 + (x[6] - 11.5)**2 <= 7954)
    m.Equation(7918*x[47] + (x[3] - 14)**2 + (x[7] - 11.5)**2 <= 7954)
    m.Equation(6972*x[48] + (x[0] - 47.5)**2 + (x[4] - 83)**2 <= 7072)
    m.Equation(6832*x[49] + (x[1] - 46.5)**2 + (x[5] - 82.5)**2 <= 6932)
    m.Equation(7158.25*x[50] + (x[2] - 48.5)**2 + (x[6] - 81.5)**2 <= 7258.25)
    m.Equation(7197*x[51] + (x[3] - 49)**2 + (x[7] - 81.5)**2 <= 7297)
    m.Equation(x[1] - x[0] + x[8] >= 0)
    m.Equation(x[2] - x[0] + x[9] >= 0)
    m.Equation(x[3] - x[0] + x[10] >= 0)
    m.Equation(x[2] - x[1] + x[11] >= 0)
    m.Equation(x[3] - x[1] + x[12] >= 0)
    m.Equation(x[3] - x[2] + x[13] >= 0)
    m.Equation(x[0] - x[1] + x[8] >= 0)
    m.Equation(x[0] - x[2] + x[9] >= 0)
    m.Equation(x[0] - x[3] + x[10] >= 0)
    m.Equation(x[1] - x[2] + x[11] >= 0)
    m.Equation(x[1] - x[3] + x[12] >= 0)
    m.Equation(x[2] - x[3] + x[13] >= 0)
    m.Equation(x[5] - x[4] + x[14] >= 0)
    m.Equation(x[6] - x[4] + x[15] >= 0)
    m.Equation(x[7] - x[4] + x[16] >= 0)
    m.Equation(x[6] - x[5] + x[17] >= 0)
    m.Equation(x[7] - x[5] + x[18] >= 0)
    m.Equation(x[7] - x[6] + x[19] >= 0)
    m.Equation(x[4] - x[5] + x[14] >= 0)
    m.Equation(x[4] - x[6] + x[15] >= 0)
    m.Equation(x[4] - x[7] + x[16] >= 0)
    m.Equation(x[5] - x[6] + x[17] >= 0)
    m.Equation(x[5] - x[7] + x[18] >= 0)
    m.Equation(x[6] - x[7] + x[19] >= 0)
    m.Equation(x[0] - x[1] + 51*x[20] <= 45)
    m.Equation(x[0] - x[2] + 51*x[21] <= 47)
    m.Equation(x[0] - x[3] + 51*x[22] <= 47.5)
    m.Equation(x[1] - x[2] + 51*x[23] <= 46)
    m.Equation(x[1] - x[3] + 51*x[24] <= 46.5)
    m.Equation(x[2] - x[3] + 51*x[25] <= 48.5)
    m.Equation(x[1] - x[0] + 51*x[26] <= 45)
    m.Equation(x[2] - x[0] + 51*x[27] <= 47)
    m.Equation(x[3] - x[0] + 51*x[28] <= 47.5)
    m.Equation(x[2] - x[1] + 51*x[29] <= 46)
    m.Equation(x[3] - x[1] + 51*x[30] <= 46.5)
    m.Equation(x[3] - x[2] + 51*x[31] <= 48.5)
    m.Equation(x[4] - x[5] + 86*x[32] <= 80.5)
    m.Equation(x[4] - x[6] + 86*x[33] <= 81.5)
    m.Equation(x[4] - x[7] + 86*x[34] <= 81.5)
    m.Equation(x[5] - x[6] + 86*x[35] <= 82)
    m.Equation(x[5] - x[7] + 86*x[36] <= 82)
    m.Equation(x[6] - x[7] + 86*x[37] <= 83)
    m.Equation(x[5] - x[4] + 86*x[38] <= 80.5)
    m.Equation(x[6] - x[4] + 86*x[39] <= 81.5)
    m.Equation(x[7] - x[4] + 86*x[40] <= 81.5)
    m.Equation(x[6] - x[5] + 86*x[41] <= 82)
    m.Equation(x[7] - x[5] + 86*x[42] <= 82)
    m.Equation(x[7] - x[6] + 86*x[43] <= 83)
    m.Equation(x[20] + x[26] + x[32] + x[38] == 1)
    m.Equation(x[21] + x[27] + x[33] + x[39] == 1)
    m.Equation(x[22] + x[28] + x[34] + x[40] == 1)
    m.Equation(x[23] + x[29] + x[35] + x[41] == 1)
    m.Equation(x[24] + x[30] + x[36] + x[42] == 1)
    m.Equation(x[25] + x[31] + x[37] + x[43] == 1)
    m.Equation(x[44] + x[48] == 1)
    m.Equation(x[45] + x[49] == 1)
    m.Equation(x[46] + x[50] == 1)
    m.Equation(x[47] + x[51] == 1)
    m.Minimize(300*x[8] + 240*x[9] + 210*x[10] + 100*x[11] + 150*x[12] + 120*x[13] + 300*x[14] + 240*x[15] + 210*x[16]
        + 100*x[17] + 150*x[18] + 120*x[19])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
