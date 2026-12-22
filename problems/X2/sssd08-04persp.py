"""sssd08-04persp

Set:          X2, MINLPLib
Application:  Service System Design
Type:         MINLP, minimize
Solver size:  88 variables (44 integer), 40 equations, 28 slacks
Model:        60 variables, 40 constraints (12 equalities), 160 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    182022.5703, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       sssd08-04persp.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(1.11031856270584, lb=0))
    x.append(m.Var(1.47346120210071, lb=0))
    x.append(m.Var(2.45215090742002, lb=0))
    x.append(m.Var(1.49443619616504, lb=0))
    x += [m.Var(0.175379297755911, lb=0) for _ in range(3)]
    x += [m.Var(0.198569411000437, lb=0) for _ in range(3)]
    x += [m.Var(0.23677517516682, lb=0) for _ in range(3)]
    x += [m.Var(0.199702601929659, lb=0) for _ in range(3)]
    x += [m.Var(0.333333333333333, lb=0, ub=1, integer=integer) for _ in range(12)]
    x += [m.Var(0.25, lb=0, ub=1, integer=integer) for _ in range(32)]
    m.Equation(x[4]*x[16] + x[4]*x[0] - x[0]*x[16] <= 0)
    m.Equation(x[5]*x[17] + x[5]*x[0] - x[0]*x[17] <= 0)
    m.Equation(x[6]*x[18] + x[6]*x[0] - x[0]*x[18] <= 0)
    m.Equation(x[7]*x[19] + x[7]*x[1] - x[1]*x[19] <= 0)
    m.Equation(x[8]*x[20] + x[8]*x[1] - x[1]*x[20] <= 0)
    m.Equation(x[9]*x[21] + x[9]*x[1] - x[1]*x[21] <= 0)
    m.Equation(x[10]*x[22] + x[10]*x[2] - x[2]*x[22] <= 0)
    m.Equation(x[11]*x[23] + x[11]*x[2] - x[2]*x[23] <= 0)
    m.Equation(x[12]*x[24] + x[12]*x[2] - x[2]*x[24] <= 0)
    m.Equation(x[13]*x[25] + x[13]*x[3] - x[3]*x[25] <= 0)
    m.Equation(x[14]*x[26] + x[14]*x[3] - x[3]*x[26] <= 0)
    m.Equation(x[15]*x[27] + x[15]*x[3] - x[3]*x[27] <= 0)
    m.Equation(0.990828132*x[28] - 1.730889404*x[4] - 3.461778808*x[5] - 5.192668212*x[6] + 0.7867768*x[32]
        + 1.1494727*x[36] + 1.090185213*x[40] + 0.861308711*x[44] + 0.646379815*x[48] + 1.205697202*x[52]
        + 0.554843463*x[56] == 0)
    m.Equation(0.990828132*x[29] - 1.528745876*x[7] - 3.057491752*x[8] - 4.586237628*x[9] + 0.7867768*x[33]
        + 1.1494727*x[37] + 1.090185213*x[41] + 0.861308711*x[45] + 0.646379815*x[49] + 1.205697202*x[53]
        + 0.554843463*x[57] == 0)
    m.Equation(0.990828132*x[30] - 1.282069237*x[10] - 2.564138474*x[11] - 3.846207711*x[12] + 0.7867768*x[34]
        + 1.1494727*x[38] + 1.090185213*x[42] + 0.861308711*x[46] + 0.646379815*x[50] + 1.205697202*x[54]
        + 0.554843463*x[58] == 0)
    m.Equation(0.990828132*x[31] - 1.520071172*x[13] - 3.040142344*x[14] - 4.560213516*x[15] + 0.7867768*x[35]
        + 1.1494727*x[39] + 1.090185213*x[43] + 0.861308711*x[47] + 0.646379815*x[51] + 1.205697202*x[55]
        + 0.554843463*x[59] == 0)
    m.Equation(x[28] + x[29] + x[30] + x[31] == 1)
    m.Equation(x[32] + x[33] + x[34] + x[35] == 1)
    m.Equation(x[36] + x[37] + x[38] + x[39] == 1)
    m.Equation(x[40] + x[41] + x[42] + x[43] == 1)
    m.Equation(x[44] + x[45] + x[46] + x[47] == 1)
    m.Equation(x[48] + x[49] + x[50] + x[51] == 1)
    m.Equation(x[52] + x[53] + x[54] + x[55] == 1)
    m.Equation(x[56] + x[57] + x[58] + x[59] == 1)
    m.Equation(x[16] + x[17] + x[18] <= 1)
    m.Equation(x[19] + x[20] + x[21] <= 1)
    m.Equation(x[22] + x[23] + x[24] <= 1)
    m.Equation(x[25] + x[26] + x[27] <= 1)
    m.Equation(x[4] - x[16] <= 0)
    m.Equation(x[5] - x[17] <= 0)
    m.Equation(x[6] - x[18] <= 0)
    m.Equation(x[7] - x[19] <= 0)
    m.Equation(x[8] - x[20] <= 0)
    m.Equation(x[9] - x[21] <= 0)
    m.Equation(x[10] - x[22] <= 0)
    m.Equation(x[11] - x[23] <= 0)
    m.Equation(x[12] - x[24] <= 0)
    m.Equation(x[13] - x[25] <= 0)
    m.Equation(x[14] - x[26] <= 0)
    m.Equation(x[15] - x[27] <= 0)
    m.Minimize(67691.6374379371*x[0] + 67691.6374379371*x[1] + 67691.6374379371*x[2] + 67691.6374379371*x[3]
        + 270.520699*x[16] + 100.444790162654*x[17] + 64.9166596734302*x[18] + 330.80933975*x[19]
        + 110.205022516595*x[20] + 67.4648851252699*x[21] + 297.23545225*x[22] + 96.7703053435877*x[23]
        + 58.5635369942729*x[24] + 252.028512*x[25] + 91.7540307917193*x[26] + 58.7189192724058*x[27]
        + 222.395350591392*x[28] + 582.786400468795*x[29] + 119.753843399653*x[30]
        + 338.549698035479*x[31] + 119.783636606301*x[32] + 409.374679229076*x[33] + 278.20529021903*x[34]
        + 306.426594992684*x[35] + 441.233650379831*x[36] + 153.049293317818*x[37]
        + 439.090557840933*x[38] + 175.155823424664*x[39] + 612.328425893001*x[40]
        + 146.717315955674*x[41] + 676.916374379371*x[42] + 425.643803755754*x[43]
        + 476.000407399777*x[44] + 218.667102585295*x[45] + 429.494068158725*x[46]
        + 260.065761415496*x[47] + 228.081133173702*x[48] + 290.916261365409*x[49]
        + 358.983740312016*x[50] + 303.078553779965*x[51] + 224.102176788463*x[52]
        + 372.279886491354*x[53] + 217.090150838618*x[54] + 84.469492807076*x[55] + 274.179320847966*x[56]
        + 209.61866336051*x[57] + 205.445642503502*x[58] + 144.701484010017*x[59])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
