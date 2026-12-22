"""clay0304m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  152 variables (36 integer), 106 equations, 96 slacks
Model:        56 variables, 106 constraints (10 equalities), 240 linear or quadratic nonzeros
Features:     convex; mixed binary; quadratic constraints
Reference:    40262.38753, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       clay0304m.nl
Also in:      X3/clay0304m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(11.5, lb=11.5, ub=52.5))
    x.append(m.Var(12.5, lb=12.5, ub=51.5))
    x.append(m.Var(10.5, lb=10.5, ub=53.5))
    x.append(m.Var(10, lb=10, ub=54))
    x.append(m.Var(7, lb=7, ub=82))
    x.append(m.Var(6.5, lb=6.5, ub=82.5))
    x += [m.Var(5.5, lb=5.5, ub=83.5) for _ in range(2)]
    x += [m.Var(0, lb=0) for _ in range(12)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(36)]
    m.Equation(6814*x[44] + (x[0] - 17.5)**2 + (x[4] - 7)**2 <= 6850)
    m.Equation(6678*x[45] + (x[1] - 18.5)**2 + (x[5] - 7.5)**2 <= 6714)
    m.Equation(6958*x[46] + (x[2] - 16.5)**2 + (x[6] - 8.5)**2 <= 6994)
    m.Equation(7033*x[47] + (x[3] - 16)**2 + (x[7] - 8.5)**2 <= 7069)
    m.Equation(6556*x[48] + (x[0] - 52.5)**2 + (x[4] - 77)**2 <= 6581)
    m.Equation(6697*x[49] + (x[1] - 53.5)**2 + (x[5] - 77.5)**2 <= 6722)
    m.Equation(6985*x[50] + (x[2] - 51.5)**2 + (x[6] - 78.5)**2 <= 7010)
    m.Equation(6985*x[51] + (x[3] - 51)**2 + (x[7] - 78.5)**2 <= 7010)
    m.Equation(2025*x[52] + (x[0] - 32.5)**2 + (x[4] - 47)**2 <= 2041)
    m.Equation(2106*x[53] + (x[1] - 33.5)**2 + (x[5] - 47.5)**2 <= 2122)
    m.Equation(2317*x[54] + (x[2] - 31.5)**2 + (x[6] - 48.5)**2 <= 2333)
    m.Equation(2362*x[55] + (x[3] - 31)**2 + (x[7] - 48.5)**2 <= 2378)
    m.Equation(5950*x[44] + (x[0] - 17.5)**2 + (x[4] - 13)**2 <= 5986)
    m.Equation(5953*x[45] + (x[1] - 18.5)**2 + (x[5] - 12.5)**2 <= 5989)
    m.Equation(6517*x[46] + (x[2] - 16.5)**2 + (x[6] - 11.5)**2 <= 6553)
    m.Equation(6592*x[47] + (x[3] - 16)**2 + (x[7] - 11.5)**2 <= 6628)
    m.Equation(7432*x[48] + (x[0] - 52.5)**2 + (x[4] - 83)**2 <= 7457)
    m.Equation(7432*x[49] + (x[1] - 53.5)**2 + (x[5] - 82.5)**2 <= 7457)
    m.Equation(7432*x[50] + (x[2] - 51.5)**2 + (x[6] - 81.5)**2 <= 7457)
    m.Equation(7432*x[51] + (x[3] - 51)**2 + (x[7] - 81.5)**2 <= 7457)
    m.Equation(2541*x[52] + (x[0] - 32.5)**2 + (x[4] - 53)**2 <= 2557)
    m.Equation(2541*x[53] + (x[1] - 33.5)**2 + (x[5] - 52.5)**2 <= 2557)
    m.Equation(2584*x[54] + (x[2] - 31.5)**2 + (x[6] - 51.5)**2 <= 2600)
    m.Equation(2629*x[55] + (x[3] - 31)**2 + (x[7] - 51.5)**2 <= 2645)
    m.Equation(7189*x[44] + (x[0] - 12.5)**2 + (x[4] - 7)**2 <= 7225)
    m.Equation(7189*x[45] + (x[1] - 11.5)**2 + (x[5] - 7.5)**2 <= 7225)
    m.Equation(7189*x[46] + (x[2] - 13.5)**2 + (x[6] - 8.5)**2 <= 7225)
    m.Equation(7189*x[47] + (x[3] - 14)**2 + (x[7] - 8.5)**2 <= 7225)
    m.Equation(6171*x[48] + (x[0] - 47.5)**2 + (x[4] - 77)**2 <= 6196)
    m.Equation(6172*x[49] + (x[1] - 46.5)**2 + (x[5] - 77.5)**2 <= 6197)
    m.Equation(6748*x[50] + (x[2] - 48.5)**2 + (x[6] - 78.5)**2 <= 6773)
    m.Equation(6825*x[51] + (x[3] - 49)**2 + (x[7] - 78.5)**2 <= 6850)
    m.Equation(2209*x[52] + (x[0] - 27.5)**2 + (x[4] - 47)**2 <= 2225)
    m.Equation(2290*x[53] + (x[1] - 26.5)**2 + (x[5] - 47.5)**2 <= 2306)
    m.Equation(2458*x[54] + (x[2] - 28.5)**2 + (x[6] - 48.5)**2 <= 2474)
    m.Equation(2458*x[55] + (x[3] - 29)**2 + (x[7] - 48.5)**2 <= 2474)
    m.Equation(6325*x[44] + (x[0] - 12.5)**2 + (x[4] - 13)**2 <= 6361)
    m.Equation(6464*x[45] + (x[1] - 11.5)**2 + (x[5] - 12.5)**2 <= 6500)
    m.Equation(6748*x[46] + (x[2] - 13.5)**2 + (x[6] - 11.5)**2 <= 6784)
    m.Equation(6748*x[47] + (x[3] - 14)**2 + (x[7] - 11.5)**2 <= 6784)
    m.Equation(7047*x[48] + (x[0] - 47.5)**2 + (x[4] - 83)**2 <= 7072)
    m.Equation(6907*x[49] + (x[1] - 46.5)**2 + (x[5] - 82.5)**2 <= 6932)
    m.Equation(7195*x[50] + (x[2] - 48.5)**2 + (x[6] - 81.5)**2 <= 7220)
    m.Equation(7272*x[51] + (x[3] - 49)**2 + (x[7] - 81.5)**2 <= 7297)
    m.Equation(2725*x[52] + (x[0] - 27.5)**2 + (x[4] - 53)**2 <= 2741)
    m.Equation(2725*x[53] + (x[1] - 26.5)**2 + (x[5] - 52.5)**2 <= 2741)
    m.Equation(2725*x[54] + (x[2] - 28.5)**2 + (x[6] - 51.5)**2 <= 2741)
    m.Equation(2725*x[55] + (x[3] - 29)**2 + (x[7] - 51.5)**2 <= 2741)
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
    m.Equation(x[0] - x[1] + 46*x[20] <= 40)
    m.Equation(x[0] - x[2] + 46*x[21] <= 42)
    m.Equation(x[0] - x[3] + 46*x[22] <= 42.5)
    m.Equation(x[1] - x[2] + 46*x[23] <= 41)
    m.Equation(x[1] - x[3] + 46*x[24] <= 41.5)
    m.Equation(x[2] - x[3] + 46*x[25] <= 43.5)
    m.Equation(x[1] - x[0] + 46*x[26] <= 40)
    m.Equation(x[2] - x[0] + 46*x[27] <= 42)
    m.Equation(x[3] - x[0] + 46*x[28] <= 42.5)
    m.Equation(x[2] - x[1] + 46*x[29] <= 41)
    m.Equation(x[3] - x[1] + 46*x[30] <= 41.5)
    m.Equation(x[3] - x[2] + 46*x[31] <= 43.5)
    m.Equation(x[4] - x[5] + 81*x[32] <= 75.5)
    m.Equation(x[4] - x[6] + 81*x[33] <= 76.5)
    m.Equation(x[4] - x[7] + 81*x[34] <= 76.5)
    m.Equation(x[5] - x[6] + 81*x[35] <= 77)
    m.Equation(x[5] - x[7] + 81*x[36] <= 77)
    m.Equation(x[6] - x[7] + 81*x[37] <= 78)
    m.Equation(x[5] - x[4] + 81*x[38] <= 75.5)
    m.Equation(x[6] - x[4] + 81*x[39] <= 76.5)
    m.Equation(x[7] - x[4] + 81*x[40] <= 76.5)
    m.Equation(x[6] - x[5] + 81*x[41] <= 77)
    m.Equation(x[7] - x[5] + 81*x[42] <= 77)
    m.Equation(x[7] - x[6] + 81*x[43] <= 78)
    m.Equation(x[20] + x[26] + x[32] + x[38] == 1)
    m.Equation(x[21] + x[27] + x[33] + x[39] == 1)
    m.Equation(x[22] + x[28] + x[34] + x[40] == 1)
    m.Equation(x[23] + x[29] + x[35] + x[41] == 1)
    m.Equation(x[24] + x[30] + x[36] + x[42] == 1)
    m.Equation(x[25] + x[31] + x[37] + x[43] == 1)
    m.Equation(x[44] + x[48] + x[52] == 1)
    m.Equation(x[45] + x[49] + x[53] == 1)
    m.Equation(x[46] + x[50] + x[54] == 1)
    m.Equation(x[47] + x[51] + x[55] == 1)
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
