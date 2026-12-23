"""pool_s_41018

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  63 variables (13 integer), 39 equations, 31 slacks
Model:        32 variables, 39 constraints (8 equalities), 124 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -403.987911333, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41018.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=55.391))
    x.append(m.Var(0, lb=0, ub=15.71))
    x.append(m.Var(0, lb=0, ub=52.425))
    x.append(m.Var(2.6275, lb=1.187, ub=4.068))
    x.append(m.Var(3.283, lb=1.607, ub=4.959))
    x.append(m.Var(2.7285000000000004, lb=0.73, ub=4.727))
    x.append(m.Var(2.6275, lb=1.187, ub=4.068))
    x.append(m.Var(3.283, lb=1.607, ub=4.959))
    x.append(m.Var(2.7285000000000004, lb=0.73, ub=4.727))
    x.append(m.Var(0, lb=0, ub=36.595))
    x.append(m.Var(0, lb=0, ub=35.179))
    x.append(m.Var(0, lb=0, ub=18.15))
    x.append(m.Var(0, lb=0, ub=26.846))
    x.append(m.Var(0, lb=0, ub=32.562))
    x.append(m.Var(0, lb=0, ub=23.608))
    x.append(m.Var(0, lb=0, ub=27.244))
    x.append(m.Var(0, lb=0, ub=31.16))
    x.append(m.Var(0, lb=0, ub=31.719))
    x.append(m.Var(0, lb=0, ub=19.465))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    m.Equation(1.291*x[9] + 1.752*x[10] + 4.068*x[12] + 1.187*x[14] - x[3]*x[0] == 0)
    m.Equation(1.909*x[9] + 4.959*x[10] + 1.607*x[12] + 2.849*x[14] - x[4]*x[0] == 0)
    m.Equation(2.568*x[9] + 0.73*x[10] + 4.47*x[12] + 4.727*x[14] - x[5]*x[0] == 0)
    m.Equation(1.752*x[11] + 4.068*x[13] + 1.187*x[15] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(4.959*x[11] + 1.607*x[13] + 2.849*x[15] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(0.73*x[11] + 4.47*x[13] + 4.727*x[15] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(x[6]*x[1] - 3.929*x[1] <= 0)
    m.Equation(x[7]*x[1] - 2.616*x[1] <= 0)
    m.Equation(x[8]*x[1] - 3.8*x[1] <= 0)
    m.Equation(x[3]*x[0] - 2.269*x[0] - 2.269*x[2] + x[6]*x[2] <= 0)
    m.Equation(x[4]*x[0] - 3.112*x[0] - 3.112*x[2] + x[7]*x[2] <= 0)
    m.Equation(x[5]*x[0] - 3.319*x[0] - 3.319*x[2] + x[8]*x[2] <= 0)
    m.Equation(x[9] - 36.595*x[19] <= 0)
    m.Equation(x[10] - 35.179*x[20] <= 0)
    m.Equation(x[11] - 18.15*x[21] <= 0)
    m.Equation(x[12] - 26.846*x[22] <= 0)
    m.Equation(x[13] - 32.562*x[23] <= 0)
    m.Equation(x[14] - 23.608*x[24] <= 0)
    m.Equation(x[15] - 27.244*x[25] <= 0)
    m.Equation(x[0] - 55.391*x[26] <= 0)
    m.Equation(x[1] - 15.71*x[27] <= 0)
    m.Equation(x[2] - 52.425*x[28] <= 0)
    m.Equation(x[16] - 31.16*x[29] <= 0)
    m.Equation(x[17] - 31.719*x[30] <= 0)
    m.Equation(x[18] - 19.465*x[31] <= 0)
    m.Equation(x[9] + x[16] <= 23.179)
    m.Equation(x[10] + x[11] <= 24.825)
    m.Equation(x[12] + x[13] + x[17] <= 28.012)
    m.Equation(x[14] + x[15] + x[18] <= 30.999)
    m.Equation(x[16] + x[17] + x[18] <= 10.001)
    m.Equation(x[1] <= 10.001)
    m.Equation(x[0] + x[2] <= 106.962)
    m.Equation(x[9] - x[0] + x[10] + x[12] + x[14] == 0)
    m.Equation(x[11] - x[1] - x[2] + x[13] + x[15] == 0)
    m.Equation(x[9] + x[10] + x[12] + x[14] <= 59.89)
    m.Equation(x[11] + x[13] + x[15] <= 56.45)
    m.Equation(0.8729999999999998*x[17] - 1.904*x[16] - 2.008*x[18] <= 0)
    m.Equation(0.16400000000000015*x[18] - 0.776*x[16] - 1.078*x[17] <= 0)
    m.Equation(0.018000000000000238*x[16] + 1.92*x[17] + 2.1770000000000005*x[18] <= 0)
    m.Minimize(7.894*x[9] - 10.618*x[0] - 10.503*x[1] - 10.618*x[2] + 6.048*x[10] + 6.048*x[11] + 4.712*x[12]
        + 4.712*x[13] + 6.179*x[14] + 6.179*x[15] - 3.365*x[16] - 6.547000000000001*x[17] - 5.08*x[18]
        + 11.368*x[19] + 9.003*x[20] + 21.898*x[21] + 14.789*x[22] + 24.342*x[23] + 5.569*x[24]
        + 4.429*x[25] + 14.51*x[26] + 20.112*x[27] + 6.28*x[28] + 8.835*x[29] + 5.329*x[30] + 2.695*x[31])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
