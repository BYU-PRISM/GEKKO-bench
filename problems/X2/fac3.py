"""fac3

Set:          X2, MINLPLib
Application:  Multi-commodity capacity facility location-allocation
Type:         MIQP, minimize
Solver size:  78 variables (12 integer), 33 equations, 12 slacks
Model:        66 variables, 33 constraints (21 equalities), 162 linear or quadratic nonzeros
Features:     convex; mixed binary
Reference:    31982309.85, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       fac3.nl
Also in:      X1/fac3, X3/fac3
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1000) for _ in range(54)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(x[0] + x[2] + x[4] + x[6] + x[8] + x[10] + x[12] + x[14] + x[16] <= 60)
    m.Equation(x[1] + x[3] + x[5] + x[7] + x[9] + x[11] + x[13] + x[15] + x[17] <= 60)
    m.Equation(x[18] + x[20] + x[22] + x[24] + x[26] + x[28] + x[30] + x[32] + x[34] <= 60)
    m.Equation(x[19] + x[21] + x[23] + x[25] + x[27] + x[29] + x[31] + x[33] + x[35] <= 60)
    m.Equation(x[36] + x[38] + x[40] + x[42] + x[44] + x[46] + x[48] + x[50] + x[52] <= 60)
    m.Equation(x[37] + x[39] + x[41] + x[43] + x[45] + x[47] + x[49] + x[51] + x[53] <= 60)
    m.Equation(x[0] + x[18] + x[36] - 60*x[54] == 0)
    m.Equation(x[1] + x[19] + x[37] - 60*x[54] == 0)
    m.Equation(x[2] + x[20] + x[38] - 60*x[55] == 0)
    m.Equation(x[3] + x[21] + x[39] - 60*x[55] == 0)
    m.Equation(x[4] + x[22] + x[40] - 60*x[56] == 0)
    m.Equation(x[5] + x[23] + x[41] - 60*x[56] == 0)
    m.Equation(x[6] + x[24] + x[42] - 60*x[57] == 0)
    m.Equation(x[7] + x[25] + x[43] - 60*x[57] == 0)
    m.Equation(x[8] + x[26] + x[44] - 60*x[58] == 0)
    m.Equation(x[9] + x[27] + x[45] - 60*x[58] == 0)
    m.Equation(x[10] + x[28] + x[46] - 60*x[59] == 0)
    m.Equation(x[11] + x[29] + x[47] - 60*x[59] == 0)
    m.Equation(x[12] + x[30] + x[48] - 60*x[60] == 0)
    m.Equation(x[13] + x[31] + x[49] - 60*x[60] == 0)
    m.Equation(x[14] + x[32] + x[50] - 60*x[61] == 0)
    m.Equation(x[15] + x[33] + x[51] - 60*x[61] == 0)
    m.Equation(x[16] + x[34] + x[52] - 60*x[62] == 0)
    m.Equation(x[17] + x[35] + x[53] - 60*x[62] == 0)
    m.Equation(120*x[54] + 120*x[55] + 120*x[56] - 2749.5*x[63] <= 0)
    m.Equation(120*x[57] + 120*x[58] + 120*x[59] - 2872.94*x[64] <= 0)
    m.Equation(120*x[60] + 120*x[61] + 120*x[62] - 2508.06*x[65] <= 0)
    m.Equation(120*x[54] + 120*x[55] + 120*x[56] - 50*x[63] >= 0)
    m.Equation(120*x[57] + 120*x[58] + 120*x[59] - 50*x[64] >= 0)
    m.Equation(120*x[60] + 120*x[61] + 120*x[62] - 50*x[65] >= 0)
    m.Equation(x[54] + x[57] + x[60] == 1)
    m.Equation(x[55] + x[58] + x[61] == 1)
    m.Equation(x[56] + x[59] + x[62] == 1)
    m.Minimize(2481400*x[63] + 2156460*x[64] + 2097730*x[65]
        + 276.28*(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[18] + x[19] + x[20] + x[21] + x[22] + x[23] + x[36] + x[37]
        + x[38] + x[39] + x[40] + x[41])**2
        + 792.912*(x[6] + x[7] + x[8] + x[9] + x[10] + x[11] + x[24] + x[25] + x[26] + x[27] + x[28] + x[29] + x[42]
        + x[43] + x[44] + x[45] + x[46] + x[47])**2
        + 991.679*(x[12] + x[13] + x[14] + x[15] + x[16] + x[17] + x[30] + x[31] + x[32] + x[33] + x[34] + x[35] + x[48]
        + x[49] + x[50] + x[51] + x[52] + x[53])**2
        + 115.274*x[0] + 98.5559*x[1] + 142.777*x[2] + 33.9886*x[3] + 163.087*x[4] + 10.4376*x[5]
        + 234.406*x[6] + 142.066*x[7] + 50.6436*x[8] + 123.61*x[9] + 242.356*x[10] + 135.071*x[11]
        + 10.7347*x[12] + 56.0272*x[13] + 14.912*x[14] + 169.218*x[15] + 209.028*x[16] + 259.29*x[17]
        + 165.41*x[18] + 40.7497*x[19] + 124.907*x[20] + 18.495*x[21] + 95.2789*x[22] + 251.899*x[23]
        + 114.185*x[24] + 37.8148*x[25] + 10.5547*x[26] + 52.5162*x[27] + 37.4727*x[28] + 254.843*x[29]
        + 266.645*x[30] + 136.583*x[31] + 15.092*x[32] + 194.101*x[33] + 78.768*x[34] + 120.36*x[35]
        + 257.318*x[36] + 172.747*x[37] + 142.813*x[38] + 251.331*x[39] + 15.9113*x[40] + 48.8251*x[41]
        + 289.116*x[42] + 129.705*x[43] + 275.621*x[44] + 20.2235*x[45] + 253.789*x[46] + 56.7474*x[47]
        + 201.646*x[48] + 164.573*x[49] + 295.157*x[50] + 151.474*x[51] + 221.794*x[52] + 278.304*x[53])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
