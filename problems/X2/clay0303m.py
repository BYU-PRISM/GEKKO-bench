"""clay0303m

Set:          X2, MINLPLib
Application:  Layout
Type:         MINLP, minimize
Solver size:  93 variables (21 integer), 66 equations, 60 slacks
Model:        33 variables, 66 constraints (6 equalities), 135 linear or quadratic nonzeros
Features:     convex; mixed binary; quadratic constraints
Reference:    26669.10957, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       clay0303m.nl
Also in:      X3/clay0303m
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(11.5, lb=11.5, ub=52.5))
    x.append(m.Var(12.5, lb=12.5, ub=51.5))
    x.append(m.Var(10.5, lb=10.5, ub=53.5))
    x.append(m.Var(7, lb=7, ub=82))
    x.append(m.Var(6.5, lb=6.5, ub=82.5))
    x.append(m.Var(5.5, lb=5.5, ub=83.5))
    x += [m.Var(0, lb=0) for _ in range(6)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(21)]
    m.Equation(6814*x[24] + (x[0] - 17.5)**2 + (x[3] - 7)**2 <= 6850)
    m.Equation(6678*x[25] + (x[1] - 18.5)**2 + (x[4] - 7.5)**2 <= 6714)
    m.Equation(6958*x[26] + (x[2] - 16.5)**2 + (x[5] - 8.5)**2 <= 6994)
    m.Equation(6556*x[27] + (x[0] - 52.5)**2 + (x[3] - 77)**2 <= 6581)
    m.Equation(6697*x[28] + (x[1] - 53.5)**2 + (x[4] - 77.5)**2 <= 6722)
    m.Equation(6985*x[29] + (x[2] - 51.5)**2 + (x[5] - 78.5)**2 <= 7010)
    m.Equation(2025*x[30] + (x[0] - 32.5)**2 + (x[3] - 47)**2 <= 2041)
    m.Equation(2106*x[31] + (x[1] - 33.5)**2 + (x[4] - 47.5)**2 <= 2122)
    m.Equation(2317*x[32] + (x[2] - 31.5)**2 + (x[5] - 48.5)**2 <= 2333)
    m.Equation(5950*x[24] + (x[0] - 17.5)**2 + (x[3] - 13)**2 <= 5986)
    m.Equation(5953*x[25] + (x[1] - 18.5)**2 + (x[4] - 12.5)**2 <= 5989)
    m.Equation(6517*x[26] + (x[2] - 16.5)**2 + (x[5] - 11.5)**2 <= 6553)
    m.Equation(7432*x[27] + (x[0] - 52.5)**2 + (x[3] - 83)**2 <= 7457)
    m.Equation(7432*x[28] + (x[1] - 53.5)**2 + (x[4] - 82.5)**2 <= 7457)
    m.Equation(7432*x[29] + (x[2] - 51.5)**2 + (x[5] - 81.5)**2 <= 7457)
    m.Equation(2541*x[30] + (x[0] - 32.5)**2 + (x[3] - 53)**2 <= 2557)
    m.Equation(2541*x[31] + (x[1] - 33.5)**2 + (x[4] - 52.5)**2 <= 2557)
    m.Equation(2584*x[32] + (x[2] - 31.5)**2 + (x[5] - 51.5)**2 <= 2600)
    m.Equation(7189*x[24] + (x[0] - 12.5)**2 + (x[3] - 7)**2 <= 7225)
    m.Equation(7189*x[25] + (x[1] - 11.5)**2 + (x[4] - 7.5)**2 <= 7225)
    m.Equation(7189*x[26] + (x[2] - 13.5)**2 + (x[5] - 8.5)**2 <= 7225)
    m.Equation(6171*x[27] + (x[0] - 47.5)**2 + (x[3] - 77)**2 <= 6196)
    m.Equation(6172*x[28] + (x[1] - 46.5)**2 + (x[4] - 77.5)**2 <= 6197)
    m.Equation(6748*x[29] + (x[2] - 48.5)**2 + (x[5] - 78.5)**2 <= 6773)
    m.Equation(2209*x[30] + (x[0] - 27.5)**2 + (x[3] - 47)**2 <= 2225)
    m.Equation(2290*x[31] + (x[1] - 26.5)**2 + (x[4] - 47.5)**2 <= 2306)
    m.Equation(2458*x[32] + (x[2] - 28.5)**2 + (x[5] - 48.5)**2 <= 2474)
    m.Equation(6325*x[24] + (x[0] - 12.5)**2 + (x[3] - 13)**2 <= 6361)
    m.Equation(6464*x[25] + (x[1] - 11.5)**2 + (x[4] - 12.5)**2 <= 6500)
    m.Equation(6748*x[26] + (x[2] - 13.5)**2 + (x[5] - 11.5)**2 <= 6784)
    m.Equation(7047*x[27] + (x[0] - 47.5)**2 + (x[3] - 83)**2 <= 7072)
    m.Equation(6907*x[28] + (x[1] - 46.5)**2 + (x[4] - 82.5)**2 <= 6932)
    m.Equation(7195*x[29] + (x[2] - 48.5)**2 + (x[5] - 81.5)**2 <= 7220)
    m.Equation(2725*x[30] + (x[0] - 27.5)**2 + (x[3] - 53)**2 <= 2741)
    m.Equation(2725*x[31] + (x[1] - 26.5)**2 + (x[4] - 52.5)**2 <= 2741)
    m.Equation(2725*x[32] + (x[2] - 28.5)**2 + (x[5] - 51.5)**2 <= 2741)
    m.Equation(x[1] - x[0] + x[6] >= 0)
    m.Equation(x[2] - x[0] + x[7] >= 0)
    m.Equation(x[2] - x[1] + x[8] >= 0)
    m.Equation(x[0] - x[1] + x[6] >= 0)
    m.Equation(x[0] - x[2] + x[7] >= 0)
    m.Equation(x[1] - x[2] + x[8] >= 0)
    m.Equation(x[4] - x[3] + x[9] >= 0)
    m.Equation(x[5] - x[3] + x[10] >= 0)
    m.Equation(x[5] - x[4] + x[11] >= 0)
    m.Equation(x[3] - x[4] + x[9] >= 0)
    m.Equation(x[3] - x[5] + x[10] >= 0)
    m.Equation(x[4] - x[5] + x[11] >= 0)
    m.Equation(x[0] - x[1] + 46*x[12] <= 40)
    m.Equation(x[0] - x[2] + 46*x[13] <= 42)
    m.Equation(x[1] - x[2] + 46*x[14] <= 41)
    m.Equation(x[1] - x[0] + 46*x[15] <= 40)
    m.Equation(x[2] - x[0] + 46*x[16] <= 42)
    m.Equation(x[2] - x[1] + 46*x[17] <= 41)
    m.Equation(x[3] - x[4] + 81*x[18] <= 75.5)
    m.Equation(x[3] - x[5] + 81*x[19] <= 76.5)
    m.Equation(x[4] - x[5] + 81*x[20] <= 77)
    m.Equation(x[4] - x[3] + 81*x[21] <= 75.5)
    m.Equation(x[5] - x[3] + 81*x[22] <= 76.5)
    m.Equation(x[5] - x[4] + 81*x[23] <= 77)
    m.Equation(x[12] + x[15] + x[18] + x[21] == 1)
    m.Equation(x[13] + x[16] + x[19] + x[22] == 1)
    m.Equation(x[14] + x[17] + x[20] + x[23] == 1)
    m.Equation(x[24] + x[27] + x[30] == 1)
    m.Equation(x[25] + x[28] + x[31] == 1)
    m.Equation(x[26] + x[29] + x[32] == 1)
    m.Minimize(300*x[6] + 240*x[7] + 100*x[8] + 300*x[9] + 240*x[10] + 100*x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
