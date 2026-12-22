"""water

Set:          X2, MINLPLib
Application:  Water Network Design
Type:         NLP, minimize
Solver size:  41 variables (0 integer), 25 equations, 0 slacks
Model:        41 variables, 25 constraints (25 equalities), 66 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints; nonlinear constraints; functions:
              division powers; nonsmooth
Reference:    904.9021593, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       water.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(14)]
    x += [m.Var(0.547722557505166, lb=0.15, ub=2) for _ in range(14)]
    x.append(m.Var(7.5, lb=6.5))
    x.append(m.Var(4.25, lb=3.25))
    x.append(m.Var(0.961470588235294, lb=0, ub=2.5))
    x.append(m.Var(2.30752941176471, lb=0, ub=6))
    x.append(m.Var(17.58, lb=16.58))
    x.append(m.Var(15.92, lb=14.92))
    x.append(m.Var(13.925, lb=12.925))
    x.append(m.Var(13.26, lb=12.26))
    x.append(m.Var(9.76, lb=8.76))
    x.append(m.Var(17.08, lb=16.08))
    x += [m.Var(0) for _ in range(3)]
    m.Equation(x[28] - x[32] - 1.5722267648148*(m.abs(x[0])*x[0])/x[14]**5.33 == 0)
    m.Equation(x[28] - x[33] - 1.32004857865156*(m.abs(x[1])*x[1])/x[15]**5.33 == 0)
    m.Equation(x[28] - x[37] - 2.57705917665854*(m.abs(x[2])*x[2])/x[16]**5.33 == 0)
    m.Equation(x[29] - x[32] - 2.06257339263358*(m.abs(x[3])*x[3])/x[17]**5.33 == 0)
    m.Equation(x[29] - x[35] - 2.40235218067626*(m.abs(x[4])*x[4])/x[18]**5.33 == 0)
    m.Equation(x[29] - x[36] - 1.339*(m.abs(x[5])*x[5])/x[19]**5.33 == 0)
    m.Equation(x[29] - x[37] - 1.37419139860501*(m.abs(x[6])*x[6])/x[20]**5.33 == 0)
    m.Equation(x[32] - x[33] - 1.2916134290104*(m.abs(x[7])*x[7])/x[21]**5.33 == 0)
    m.Equation(x[32] - x[34] - 1.60230396616872*(m.abs(x[8])*x[8])/x[22]**5.33 == 0)
    m.Equation(x[32] - x[35] - 1.339*(m.abs(x[9])*x[9])/x[23]**5.33 == 0)
    m.Equation(x[32] - x[37] - 2.14329116080854*(m.abs(x[10])*x[10])/x[24]**5.33 == 0)
    m.Equation(x[34] - x[33] - 1.24561882211213*(m.abs(x[11])*x[11])/x[25]**5.33 == 0)
    m.Equation(x[35] - x[34] - 1.15157500841239*(m.abs(x[12])*x[12])/x[26]**5.33 == 0)
    m.Equation(x[35] - x[36] - 2.06257339263358*(m.abs(x[13])*x[13])/x[27]**5.33 == 0)
    m.Equation(x[38] - 1.02*(x[30]*(x[28] - 6.5)) - 1.02*(x[31]*(x[29] - 3.25)) == 0)
    m.Equation(x[39]
        - 0.069*(1526.43375224737*x[14]**1.29 + 1281.60056179763*x[15]**1.29 + 2501.99920063936*x[16]**1.29
        + 2002.49843945008*x[17]**1.29 + 2332.38075793812*x[18]**1.29 + 1300*x[19]**1.29
        + 1334.16640641263*x[20]**1.29 + 1253.99362039845*x[21]**1.29 + 1555.6349186104*x[22]**1.29
        + 1300*x[23]**1.29 + 2080.86520466848*x[24]**1.29 + 1209.33866224478*x[25]**1.29
        + 1118.03398874989*x[26]**1.29 + 2002.49843945008*x[27]**1.29) == 0)
    m.Equation(x[30] - x[0] - x[1] - x[2] == 0)
    m.Equation(x[31] - x[3] - x[4] - x[5] - x[6] == 0)
    m.Equation(x[0] + x[3] - x[7] - x[8] - x[9] - x[10] == 1.212)
    m.Equation(x[1] + x[7] + x[11] == 0.452)
    m.Equation(x[8] - x[11] + x[12] == 0.245)
    m.Equation(x[4] + x[9] - x[12] - x[13] == 0.652)
    m.Equation(x[5] + x[13] == 0.252)
    m.Equation(x[2] + x[6] + x[10] == 0.456)
    m.Equation(x[40] - 0.2*x[30] - 0.17*x[31] == 0)
    m.Minimize(10*x[38] + x[39] + 10*x[40])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
