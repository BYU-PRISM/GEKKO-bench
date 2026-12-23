"""pool_s_41002

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  58 variables (13 integer), 34 equations, 28 slacks
Model:        30 variables, 34 constraints (6 equalities), 111 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -610.50528746, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41002.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=39.188))
    x.append(m.Var(0, lb=0, ub=49.306))
    x.append(m.Var(0, lb=0, ub=30.545))
    x.append(m.Var(0, lb=0, ub=79.029))
    x.append(m.Var(2.8665000000000003, lb=2.411, ub=3.322))
    x.append(m.Var(3.1399999999999997, lb=1.398, ub=4.882))
    x.append(m.Var(2.8665000000000003, lb=2.411, ub=3.322))
    x.append(m.Var(3.1399999999999997, lb=1.398, ub=4.882))
    x.append(m.Var(0, lb=0, ub=39.493))
    x.append(m.Var(0, lb=0, ub=35.965))
    x.append(m.Var(0, lb=0, ub=31.736))
    x.append(m.Var(0, lb=0, ub=26.035))
    x.append(m.Var(0, lb=0, ub=42.026))
    x.append(m.Var(0, lb=0, ub=26.983))
    x.append(m.Var(0, lb=0, ub=35.775))
    x.append(m.Var(0, lb=0, ub=19.74))
    x.append(m.Var(0, lb=0, ub=32.835))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    m.Equation(3.115*x[8] + 2.75*x[10] + 3.322*x[12] + 2.411*x[14] - x[4]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.882*x[8] + 2.007*x[10] + 3.755*x[12] + 1.398*x[14] - x[5]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(3.115*x[9] + 2.75*x[11] + 3.322*x[13] - x[6]*x[3] == 0)
    m.Equation(4.882*x[9] + 2.007*x[11] + 3.755*x[13] - x[7]*x[3] == 0)
    m.Equation(x[4]*x[0] - 3.271*x[0] - 0.1559999999999997*x[15] <= 0)
    m.Equation(1.0739999999999998*x[15] - 3.808*x[0] + x[5]*x[0] <= 0)
    m.Equation(x[4]*x[1] - 3.216*x[1] - 3.216*x[3] + x[6]*x[3] <= 0)
    m.Equation(x[5]*x[1] - 3.413*x[1] - 3.413*x[3] + x[7]*x[3] <= 0)
    m.Equation(0.16199999999999992*x[16] - 3.16*x[2] + x[4]*x[2] <= 0)
    m.Equation(0.7709999999999999*x[16] - 2.984*x[2] + x[5]*x[2] <= 0)
    m.Equation(x[8] - 39.493*x[17] <= 0)
    m.Equation(x[9] - 35.965*x[18] <= 0)
    m.Equation(x[10] - 31.736*x[19] <= 0)
    m.Equation(x[11] - 26.035*x[20] <= 0)
    m.Equation(x[12] - 42.026*x[21] <= 0)
    m.Equation(x[13] - 26.983*x[22] <= 0)
    m.Equation(x[14] - 35.775*x[23] <= 0)
    m.Equation(x[0] - 39.188*x[24] <= 0)
    m.Equation(x[1] - 49.306*x[25] <= 0)
    m.Equation(x[2] - 30.545*x[26] <= 0)
    m.Equation(x[3] - 79.029*x[27] <= 0)
    m.Equation(x[15] - 19.74*x[28] <= 0)
    m.Equation(x[16] - 32.835*x[29] <= 0)
    m.Equation(x[8] + x[9] + x[15] <= 45.78)
    m.Equation(x[10] + x[11] <= 50.5)
    m.Equation(x[12] + x[13] + x[16] <= 57.906)
    m.Equation(x[14] <= 30.632)
    m.Equation(x[0] + x[15] <= 37.601)
    m.Equation(x[1] + x[3] <= 128.203)
    m.Equation(x[2] + x[16] <= 29.141)
    m.Equation(x[8] - x[0] - x[1] - x[2] + x[10] + x[12] + x[14] == 0)
    m.Equation(x[9] - x[3] + x[11] + x[13] == 0)
    m.Equation(x[8] + x[10] + x[12] + x[14] <= 99.228)
    m.Equation(x[9] + x[11] + x[13] <= 62.423)
    m.Minimize(3.391*x[8] - 8.761*x[0] - 9.724*x[1] - 10.245*x[2] - 9.724*x[3] + 3.391*x[9] + 6.878*x[10]
        + 6.878*x[11] + 4.331*x[12] + 4.331*x[13] + 7.63*x[14] - 5.369999999999999*x[15]
        - 5.913999999999999*x[16] + 8.31*x[17] + 18.293*x[18] + 5.22*x[19] + 10.618*x[20] + 14.779*x[21]
        + 14.997*x[22] + 12.458*x[23] + 16.815*x[24] + 22.298*x[25] + 18.034*x[26] + 8.949*x[27]
        + 22.794*x[28] + 18.336*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
