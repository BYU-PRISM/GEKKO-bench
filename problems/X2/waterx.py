"""waterx

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         MINLP, minimize
Solver size:  98 variables (14 integer), 54 equations, 28 slacks
Model:        70 variables, 54 constraints (26 equalities), 180 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints; nonlinear constraints; functions: division
              powers
Reference:    909.0278626, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       waterx.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(28)]
    x += [m.Var(0.547722557505166, lb=0.15, ub=2) for _ in range(14)]
    x.append(m.Var(11.5, lb=6.5))
    x.append(m.Var(8.25, lb=3.25))
    x.append(m.Var(0.961470588235294, lb=0, ub=2.5))
    x.append(m.Var(2.30752941176471, lb=0, ub=6))
    x.append(m.Var(21.58, lb=16.58))
    x.append(m.Var(19.92, lb=14.92))
    x.append(m.Var(17.925, lb=12.925))
    x.append(m.Var(17.26, lb=12.26))
    x.append(m.Var(13.76, lb=8.76))
    x.append(m.Var(21.08, lb=16.08))
    x += [m.Var(0) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(14)]
    m.Equation(x[42] - x[46] - (1.5722267648148*x[0] + 1.5722267648148*x[14])*(x[0] - x[14])/x[28]**5.33 == 0)
    m.Equation(x[42] - x[47] - (1.32004857865156*x[1] + 1.32004857865156*x[15])*(x[1] - x[15])/x[29]**5.33 == 0)
    m.Equation(x[42] - x[51] - (2.57705917665854*x[2] + 2.57705917665854*x[16])*(x[2] - x[16])/x[30]**5.33 == 0)
    m.Equation(x[43] - x[46] - (2.06257339263358*x[3] + 2.06257339263358*x[17])*(x[3] - x[17])/x[31]**5.33 == 0)
    m.Equation(x[43] - x[49] - (2.40235218067626*x[4] + 2.40235218067626*x[18])*(x[4] - x[18])/x[32]**5.33 == 0)
    m.Equation(x[43] - x[50] - (1.339*x[5] + 1.339*x[19])*(x[5] - x[19])/x[33]**5.33 == 0)
    m.Equation(x[43] - x[51] - (1.37419139860501*x[6] + 1.37419139860501*x[20])*(x[6] - x[20])/x[34]**5.33 == 0)
    m.Equation(x[46] - x[47] - (1.2916134290104*x[7] + 1.2916134290104*x[21])*(x[7] - x[21])/x[35]**5.33 == 0)
    m.Equation(x[46] - x[48] - (1.60230396616872*x[8] + 1.60230396616872*x[22])*(x[8] - x[22])/x[36]**5.33 == 0)
    m.Equation(x[46] - x[49] - (1.339*x[9] + 1.339*x[23])*(x[9] - x[23])/x[37]**5.33 == 0)
    m.Equation(x[46] - x[51] - (2.14329116080854*x[10] + 2.14329116080854*x[24])*(x[10] - x[24])/x[38]**5.33 == 0)
    m.Equation(x[48] - x[47] - (1.24561882211213*x[11] + 1.24561882211213*x[25])*(x[11] - x[25])/x[39]**5.33 == 0)
    m.Equation(x[49] - x[48] - (1.15157500841239*x[12] + 1.15157500841239*x[26])*(x[12] - x[26])/x[40]**5.33 == 0)
    m.Equation(x[49] - x[50] - (2.06257339263358*x[13] + 2.06257339263358*x[27])*(x[13] - x[27])/x[41]**5.33 == 0)
    m.Equation(x[52] - 1.02*(x[44]*(x[42] - 6.5)) - 1.02*(x[45]*(x[43] - 3.25)) == 0)
    m.Equation(x[53]
        - 0.069*(1526.43375224737*x[28]**1.29 + 1281.60056179763*x[29]**1.29 + 2501.99920063936*x[30]**1.29
        + 2002.49843945008*x[31]**1.29 + 2332.38075793812*x[32]**1.29 + 1300*x[33]**1.29
        + 1334.16640641263*x[34]**1.29 + 1253.99362039845*x[35]**1.29 + 1555.6349186104*x[36]**1.29
        + 1300*x[37]**1.29 + 2080.86520466848*x[38]**1.29 + 1209.33866224478*x[39]**1.29
        + 1118.03398874989*x[40]**1.29 + 2002.49843945008*x[41]**1.29) == 0)
    m.Equation(x[14] - x[0] - x[1] - x[2] + x[15] + x[16] + x[44] == 0)
    m.Equation(x[17] - x[3] - x[4] - x[5] - x[6] + x[18] + x[19] + x[20] + x[45] == 0)
    m.Equation(x[0] + x[3] - x[7] - x[8] - x[9] - x[10] - x[14] - x[17] + x[21] + x[22] + x[23] + x[24] == 1.212)
    m.Equation(x[1] + x[7] + x[11] - x[15] - x[21] - x[25] == 0.452)
    m.Equation(x[8] - x[11] + x[12] - x[22] + x[25] - x[26] == 0.245)
    m.Equation(x[4] + x[9] - x[12] - x[13] - x[18] - x[23] + x[26] + x[27] == 0.652)
    m.Equation(x[5] + x[13] - x[19] - x[27] == 0.252)
    m.Equation(x[2] + x[6] + x[10] - x[16] - x[20] - x[24] == 0.456)
    m.Equation(x[54] - 0.2*x[44] - 0.17*x[45] == 0)
    m.Equation(x[55] - x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] - x[12]
        - x[13] - x[14] - x[15] - x[16] - x[17] - x[18] - x[19] - x[20] - x[21] - x[22] - x[23] - x[24]
        - x[25] - x[26] - x[27] == 0)
    m.Equation(x[0] - 2*x[56] <= 0)
    m.Equation(x[1] - 2*x[57] <= 0)
    m.Equation(x[2] - 2*x[58] <= 0)
    m.Equation(x[3] - 2*x[59] <= 0)
    m.Equation(x[4] - 2*x[60] <= 0)
    m.Equation(x[5] - 2*x[61] <= 0)
    m.Equation(x[6] - 2*x[62] <= 0)
    m.Equation(x[7] - 2*x[63] <= 0)
    m.Equation(x[8] - 2*x[64] <= 0)
    m.Equation(x[9] - 2*x[65] <= 0)
    m.Equation(x[10] - 2*x[66] <= 0)
    m.Equation(x[11] - 2*x[67] <= 0)
    m.Equation(x[12] - 2*x[68] <= 0)
    m.Equation(x[13] - 2*x[69] <= 0)
    m.Equation(x[14] + 2*x[56] <= 2)
    m.Equation(x[15] + 2*x[57] <= 2)
    m.Equation(x[16] + 2*x[58] <= 2)
    m.Equation(x[17] + 2*x[59] <= 2)
    m.Equation(x[18] + 2*x[60] <= 2)
    m.Equation(x[19] + 2*x[61] <= 2)
    m.Equation(x[20] + 2*x[62] <= 2)
    m.Equation(x[21] + 2*x[63] <= 2)
    m.Equation(x[22] + 2*x[64] <= 2)
    m.Equation(x[23] + 2*x[65] <= 2)
    m.Equation(x[24] + 2*x[66] <= 2)
    m.Equation(x[25] + 2*x[67] <= 2)
    m.Equation(x[26] + 2*x[68] <= 2)
    m.Equation(x[27] + 2*x[69] <= 2)
    m.Minimize(10*x[52] + x[53] + 10*x[54] + x[55])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
