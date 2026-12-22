"""pool_s_41011

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  60 variables (12 integer), 38 equations, 30 slacks
Model:        30 variables, 38 constraints (8 equalities), 114 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -654.1881684, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41011.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=47.057))
    x.append(m.Var(0, lb=0, ub=59.568))
    x.append(m.Var(0, lb=0, ub=44.057))
    x.append(m.Var(2.8440000000000003, lb=2.008, ub=3.68))
    x.append(m.Var(2.142, lb=0.847, ub=3.437))
    x.append(m.Var(3.9475000000000002, lb=2.926, ub=4.969))
    x.append(m.Var(2.8440000000000003, lb=2.008, ub=3.68))
    x.append(m.Var(2.142, lb=0.847, ub=3.437))
    x.append(m.Var(3.9475000000000002, lb=2.926, ub=4.969))
    x.append(m.Var(0, lb=0, ub=24.325))
    x.append(m.Var(0, lb=0, ub=25.736))
    x.append(m.Var(0, lb=0, ub=39.286))
    x.append(m.Var(0, lb=0, ub=39.324))
    x.append(m.Var(0, lb=0, ub=34.886))
    x.append(m.Var(0, lb=0, ub=37.252))
    x.append(m.Var(0, lb=0, ub=16.197))
    x.append(m.Var(0, lb=0, ub=31.307))
    x.append(m.Var(0, lb=0, ub=36.7))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(2.924*x[10] + 2.295*x[12] - x[3]*x[0] == 0)
    m.Equation(3.226*x[10] + 3.168*x[12] - x[4]*x[0] == 0)
    m.Equation(4.969*x[10] + 2.926*x[12] - x[5]*x[0] == 0)
    m.Equation(3.68*x[9] + 2.924*x[11] + 2.295*x[13] + 2.008*x[14] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(0.847*x[9] + 3.226*x[11] + 3.168*x[13] + 3.437*x[14] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(4.097*x[9] + 4.969*x[11] + 2.926*x[13] + 4.349*x[14] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(x[3]*x[0] - 2.577*x[0] - 2.577*x[1] - 0.28200000000000003*x[16] + x[6]*x[1] <= 0)
    m.Equation(0.02400000000000002*x[16] - 3.144*x[0] - 3.144*x[1] + x[4]*x[0] + x[7]*x[1] <= 0)
    m.Equation(x[5]*x[0] - 4.073*x[0] - 4.073*x[1] - 1.1470000000000002*x[16] + x[8]*x[1] <= 0)
    m.Equation(0.09600000000000009*x[15] - 2.828*x[2] + x[6]*x[2] <= 0)
    m.Equation(0.1419999999999999*x[15] - 3.084*x[2] + x[7]*x[2] <= 0)
    m.Equation(x[8]*x[2] - 5.066*x[2] - 0.09699999999999953*x[15] <= 0)
    m.Equation(x[9] - 24.325*x[18] <= 0)
    m.Equation(x[10] - 25.736*x[19] <= 0)
    m.Equation(x[11] - 39.286*x[20] <= 0)
    m.Equation(x[12] - 39.324*x[21] <= 0)
    m.Equation(x[13] - 34.886*x[22] <= 0)
    m.Equation(x[14] - 37.252*x[23] <= 0)
    m.Equation(x[0] - 47.057*x[24] <= 0)
    m.Equation(x[1] - 59.568*x[25] <= 0)
    m.Equation(x[2] - 44.057*x[26] <= 0)
    m.Equation(x[15] - 16.197*x[27] <= 0)
    m.Equation(x[16] - 31.307*x[28] <= 0)
    m.Equation(x[17] - 36.7*x[29] <= 0)
    m.Equation(x[9] <= 10.001)
    m.Equation(x[10] + x[11] + x[15] <= 46.173)
    m.Equation(x[12] + x[13] + x[16] <= 29.14)
    m.Equation(x[14] + x[17] <= 49.376)
    m.Equation(x[17] <= 12.794)
    m.Equation(x[0] + x[1] + x[16] <= 93.259)
    m.Equation(x[2] + x[15] <= 31.23)
    m.Equation(x[10] - x[0] + x[12] == 0)
    m.Equation(x[9] - x[1] - x[2] + x[11] + x[13] + x[14] == 0)
    m.Equation(x[10] + x[12] <= 35.889)
    m.Equation(x[9] + x[11] + x[13] + x[14] <= 66.646)
    m.Equation(-(0.06000000000000005*x[17]) <= 0)
    m.Equation(-(0.008000000000000007*x[17]) <= 0)
    m.Equation(-(0.3359999999999994*x[17]) <= 0)
    m.Minimize(6.176*x[9] - 11.194*x[0] - 11.194*x[1] - 9.63*x[2] + 4.641*x[10] + 4.641*x[11] + 5.971*x[12]
        + 5.971*x[13] + 4.7*x[14] - 4.989000000000001*x[15] - 5.223000000000001*x[16]
        - 4.659999999999999*x[17] + 7.685*x[18] + 22.673*x[19] + 15.263*x[20] + 16.17*x[21] + 20.644*x[22]
        + 9.173*x[23] + 11.665*x[24] + 3.623*x[25] + 9.174*x[26] + 11.95*x[27] + 8.467*x[28] + 2.34*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
