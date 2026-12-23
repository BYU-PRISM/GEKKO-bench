"""misc-p0040

Set:          L5, Meszaros LP collection
Application:  LP relaxation of a MIPLIB problem
Type:         LP, minimize
Solver size:  63 variables (0 integer), 23 equations, 23 slacks
Model:        40 variables, 23 constraints (0 equalities), 150 linear or quadratic nonzeros
Features:     inequality constraints only
Reference:    61796.5450525, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       meszaros-misc__p0040.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=1) for _ in range(40)]
    m.Equation(-x[0] - x[1] - x[2] - x[3] <= -1)
    m.Equation(x[0] + x[1] + x[2] + x[3] <= 1)
    m.Equation(-x[4] - x[5] - x[6] - x[7] <= -1)
    m.Equation(x[4] + x[5] + x[6] + x[7] <= 1)
    m.Equation(-x[8] - x[9] - x[10] - x[11] <= -1)
    m.Equation(x[8] + x[9] + x[10] + x[11] <= 1)
    m.Equation(-x[12] - x[13] - x[14] - x[15] <= -1)
    m.Equation(x[12] + x[13] + x[14] + x[15] <= 1)
    m.Equation(-x[16] - x[17] - x[18] - x[19] <= -1)
    m.Equation(x[16] + x[17] + x[18] + x[19] <= 1)
    m.Equation(-x[20] - x[21] - x[22] - x[23] <= -1)
    m.Equation(x[20] + x[21] + x[22] + x[23] <= 1)
    m.Equation(-x[24] - x[25] - x[26] - x[27] <= -1)
    m.Equation(x[24] + x[25] + x[26] + x[27] <= 1)
    m.Equation(-x[28] - x[29] - x[30] - x[31] <= -1)
    m.Equation(x[28] + x[29] + x[30] + x[31] <= 1)
    m.Equation(-x[32] - x[33] - x[34] - x[35] <= -1)
    m.Equation(x[32] + x[33] + x[34] + x[35] <= 1)
    m.Equation(-x[36] - x[37] - x[38] - x[39] <= -1)
    m.Equation(x[36] + x[37] + x[38] + x[39] <= 1)
    m.Equation(-(1669*x[0]) - 2191*x[4] - 1553*x[8] - 1829*x[12] - 1772*x[16] - 1665*x[20] - 2220*x[24] - 1634*x[28]
        - 2211*x[32] - 2142*x[36] <= -2684)
    m.Equation(-(1669*x[1]) - 2191*x[5] - 1553*x[9] - 1829*x[13] - 1772*x[17] - 1665*x[21] - 2220*x[25] - 1634*x[29]
        - 2211*x[33] - 2142*x[37] <= -3215)
    m.Equation(-(1669*x[2]) - 2191*x[6] - 1553*x[10] - 1829*x[14] - 1772*x[18] - 1665*x[22] - 2220*x[26] - 1634*x[30]
        - 2211*x[34] - 2142*x[38] <= -1547)
    m.Minimize(5612*x[0] + 5051*x[1] + 5526*x[2] + 6033*x[3] + 7452*x[4] + 6757*x[5] + 7466*x[6] + 8161*x[7]
        + 6594*x[8] + 7189*x[9] + 6842*x[10] + 7304*x[11] + 6370*x[12] + 5781*x[13] + 6232*x[14]
        + 6794*x[15] + 6413*x[16] + 5779*x[17] + 6233*x[18] + 6616*x[19] + 5892*x[20] + 5313*x[21]
        + 5838*x[22] + 6086*x[23] + 7628*x[24] + 6989*x[25] + 7578*x[26] + 8029*x[27] + 5638*x[28]
        + 5163*x[29] + 5577*x[30] + 5986*x[31] + 7509*x[32] + 6895*x[33] + 7461*x[34] + 7951*x[35]
        + 7383*x[36] + 6779*x[37] + 7373*x[38] + 8059*x[39])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
