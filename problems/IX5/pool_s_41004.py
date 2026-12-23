"""pool_s_41004

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  54 variables (10 integer), 36 equations, 28 slacks
Model:        26 variables, 36 constraints (8 equalities), 96 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -389.767197, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41004.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=34.408))
    x.append(m.Var(0, lb=0, ub=27.865))
    x.append(m.Var(0, lb=0, ub=38.905))
    x.append(m.Var(0, lb=0, ub=39.275))
    x.append(m.Var(2.583, lb=1.226, ub=3.94))
    x.append(m.Var(3.1814999999999998, lb=1.686, ub=4.677))
    x.append(m.Var(2.321, lb=0.731, ub=3.911))
    x.append(m.Var(2.583, lb=1.226, ub=3.94))
    x.append(m.Var(3.1814999999999998, lb=1.686, ub=4.677))
    x.append(m.Var(2.321, lb=0.731, ub=3.911))
    x.append(m.Var(0, lb=0, ub=19.978))
    x.append(m.Var(0, lb=0, ub=21.354))
    x.append(m.Var(0, lb=0, ub=28.279))
    x.append(m.Var(0, lb=0, ub=36.291))
    x.append(m.Var(0, lb=0, ub=32.089))
    x.append(m.Var(0, lb=0, ub=31.094))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(10)]
    m.Equation(3.413*x[10] + 3.466*x[11] + 3.94*x[14] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(4.136*x[10] + 1.686*x[11] + 4.677*x[14] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(3.911*x[10] + 2.442*x[11] + 0.731*x[14] - x[6]*(x[0] + x[1]) == 0)
    m.Equation(3.466*x[12] + 1.226*x[13] + 3.94*x[15] - x[7]*(x[2] + x[3]) == 0)
    m.Equation(1.686*x[12] + 2.758*x[13] + 4.677*x[15] - x[8]*(x[2] + x[3]) == 0)
    m.Equation(2.442*x[12] + 2.898*x[13] + 0.731*x[15] - x[9]*(x[2] + x[3]) == 0)
    m.Equation(x[7]*x[2] - 3.137*x[2] <= 0)
    m.Equation(x[8]*x[2] - 3.52*x[2] <= 0)
    m.Equation(x[9]*x[2] - 2.044*x[2] <= 0)
    m.Equation(x[4]*x[0] - 3.212*x[0] - 3.212*x[3] + x[7]*x[3] <= 0)
    m.Equation(x[5]*x[0] - 3.701*x[0] - 3.701*x[3] + x[8]*x[3] <= 0)
    m.Equation(x[6]*x[0] - 1.896*x[0] - 1.896*x[3] + x[9]*x[3] <= 0)
    m.Equation(x[4]*x[1] - 3.734*x[1] <= 0)
    m.Equation(x[5]*x[1] - 2.677*x[1] <= 0)
    m.Equation(x[6]*x[1] - 3.205*x[1] <= 0)
    m.Equation(x[10] - 19.978*x[16] <= 0)
    m.Equation(x[11] - 21.354*x[17] <= 0)
    m.Equation(x[12] - 28.279*x[18] <= 0)
    m.Equation(x[13] - 36.291*x[19] <= 0)
    m.Equation(x[14] - 32.089*x[20] <= 0)
    m.Equation(x[15] - 31.094*x[21] <= 0)
    m.Equation(x[0] - 34.408*x[22] <= 0)
    m.Equation(x[1] - 27.865*x[23] <= 0)
    m.Equation(x[2] - 38.905*x[24] <= 0)
    m.Equation(x[3] - 39.275*x[25] <= 0)
    m.Equation(x[10] <= 10.001)
    m.Equation(x[11] + x[12] <= 29.519)
    m.Equation(x[13] <= 27.853)
    m.Equation(x[14] + x[15] <= 32.543)
    m.Equation(x[2] <= 37.39)
    m.Equation(x[0] + x[3] <= 37.483)
    m.Equation(x[1] <= 27.323)
    m.Equation(x[10] - x[0] - x[1] + x[11] + x[14] == 0)
    m.Equation(x[12] - x[2] - x[3] + x[13] + x[15] == 0)
    m.Equation(x[10] + x[11] + x[14] <= 25.52)
    m.Equation(x[12] + x[13] + x[15] <= 68.392)
    m.Minimize(3.926*x[10] - 11.832*x[0] - 10.369*x[1] - 10.978*x[2] - 11.832*x[3] + 6.227*x[11] + 6.227*x[12]
        + 6.737*x[13] + 5.704*x[14] + 5.704*x[15] + 22.775*x[16] + 18.645*x[17] + 14.889*x[18]
        + 6.024*x[19] + 19.692*x[20] + 19.791*x[21] + 2.164*x[22] + 8.786*x[23] + 5.015*x[24]
        + 4.345*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
