"""sssd08-04

Set:          X2, MINLPLib
Application:  Service System Design
Type:         MINLP, minimize
Solver size:  88 variables (44 integer), 40 equations, 28 slacks
Model:        60 variables, 40 constraints (12 equalities), 172 linear or quadratic nonzeros
Features:     convex; mixed binary; nonlinear constraints; functions: division
Reference:    182022.5703, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       sssd08-04.nl
Also in:      X3/sssd08-04
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0) for _ in range(16)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(44)]
    m.Equation(x[4] - x[0]/(x[0] + 1) <= 0)
    m.Equation(x[5] - x[0]/(x[0] + 1) <= 0)
    m.Equation(x[6] - x[0]/(x[0] + 1) <= 0)
    m.Equation(x[7] - x[1]/(x[1] + 1) <= 0)
    m.Equation(x[8] - x[1]/(x[1] + 1) <= 0)
    m.Equation(x[9] - x[1]/(x[1] + 1) <= 0)
    m.Equation(x[10] - x[2]/(x[2] + 1) <= 0)
    m.Equation(x[11] - x[2]/(x[2] + 1) <= 0)
    m.Equation(x[12] - x[2]/(x[2] + 1) <= 0)
    m.Equation(x[13] - x[3]/(x[3] + 1) <= 0)
    m.Equation(x[14] - x[3]/(x[3] + 1) <= 0)
    m.Equation(x[15] - x[3]/(x[3] + 1) <= 0)
    m.Equation(0.990828132*x[16] - 1.730889404*x[4] - 3.461778808*x[5] - 5.192668212*x[6] + 0.7867768*x[20]
        + 1.1494727*x[24] + 1.090185213*x[28] + 0.861308711*x[32] + 0.646379815*x[36] + 1.205697202*x[40]
        + 0.554843463*x[44] == 0)
    m.Equation(0.990828132*x[17] - 1.528745876*x[7] - 3.057491752*x[8] - 4.586237628*x[9] + 0.7867768*x[21]
        + 1.1494727*x[25] + 1.090185213*x[29] + 0.861308711*x[33] + 0.646379815*x[37] + 1.205697202*x[41]
        + 0.554843463*x[45] == 0)
    m.Equation(0.990828132*x[18] - 1.282069237*x[10] - 2.564138474*x[11] - 3.846207711*x[12] + 0.7867768*x[22]
        + 1.1494727*x[26] + 1.090185213*x[30] + 0.861308711*x[34] + 0.646379815*x[38] + 1.205697202*x[42]
        + 0.554843463*x[46] == 0)
    m.Equation(0.990828132*x[19] - 1.520071172*x[13] - 3.040142344*x[14] - 4.560213516*x[15] + 0.7867768*x[23]
        + 1.1494727*x[27] + 1.090185213*x[31] + 0.861308711*x[35] + 0.646379815*x[39] + 1.205697202*x[43]
        + 0.554843463*x[47] == 0)
    m.Equation(x[16] + x[17] + x[18] + x[19] == 1)
    m.Equation(x[20] + x[21] + x[22] + x[23] == 1)
    m.Equation(x[24] + x[25] + x[26] + x[27] == 1)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] == 1)
    m.Equation(x[44] + x[45] + x[46] + x[47] == 1)
    m.Equation(x[48] + x[49] + x[50] <= 1)
    m.Equation(x[51] + x[52] + x[53] <= 1)
    m.Equation(x[54] + x[55] + x[56] <= 1)
    m.Equation(x[57] + x[58] + x[59] <= 1)
    m.Equation(x[4] - x[48] <= 0)
    m.Equation(x[5] - x[49] <= 0)
    m.Equation(x[6] - x[50] <= 0)
    m.Equation(x[7] - x[51] <= 0)
    m.Equation(x[8] - x[52] <= 0)
    m.Equation(x[9] - x[53] <= 0)
    m.Equation(x[10] - x[54] <= 0)
    m.Equation(x[11] - x[55] <= 0)
    m.Equation(x[12] - x[56] <= 0)
    m.Equation(x[13] - x[57] <= 0)
    m.Equation(x[14] - x[58] <= 0)
    m.Equation(x[15] - x[59] <= 0)
    m.Minimize(67691.6374379371*x[0] + 67691.6374379371*x[1] + 67691.6374379371*x[2] + 67691.6374379371*x[3]
        + 222.395350591392*x[16] + 582.786400468795*x[17] + 119.753843399653*x[18]
        + 338.549698035479*x[19] + 119.783636606301*x[20] + 409.374679229076*x[21] + 278.20529021903*x[22]
        + 306.426594992684*x[23] + 441.233650379831*x[24] + 153.049293317818*x[25]
        + 439.090557840933*x[26] + 175.155823424664*x[27] + 612.328425893001*x[28]
        + 146.717315955674*x[29] + 676.916374379371*x[30] + 425.643803755754*x[31]
        + 476.000407399777*x[32] + 218.667102585295*x[33] + 429.494068158725*x[34]
        + 260.065761415496*x[35] + 228.081133173702*x[36] + 290.916261365409*x[37]
        + 358.983740312016*x[38] + 303.078553779965*x[39] + 224.102176788463*x[40]
        + 372.279886491354*x[41] + 217.090150838618*x[42] + 84.469492807076*x[43] + 274.179320847966*x[44]
        + 209.61866336051*x[45] + 205.445642503502*x[46] + 144.701484010017*x[47] + 270.520699*x[48]
        + 100.444790162654*x[49] + 64.9166596734302*x[50] + 330.80933975*x[51] + 110.205022516595*x[52]
        + 67.4648851252699*x[53] + 297.23545225*x[54] + 96.7703053435877*x[55] + 58.5635369942729*x[56]
        + 252.028512*x[57] + 91.7540307917193*x[58] + 58.7189192724058*x[59])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
