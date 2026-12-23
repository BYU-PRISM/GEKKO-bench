"""pool_s_41005

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  60 variables (12 integer), 38 equations, 30 slacks
Model:        30 variables, 38 constraints (8 equalities), 113 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -342.790304117, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41005.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=60.332))
    x.append(m.Var(0, lb=0, ub=18.602))
    x.append(m.Var(0, lb=0, ub=37.122))
    x.append(m.Var(0, lb=0, ub=38.436))
    x.append(m.Var(0, lb=0, ub=24.648))
    x.append(m.Var(2.702, lb=1.048, ub=4.356))
    x.append(m.Var(3.0925000000000002, lb=1.99, ub=4.195))
    x.append(m.Var(3.5119999999999996, lb=2.538, ub=4.486))
    x.append(m.Var(2.702, lb=1.048, ub=4.356))
    x.append(m.Var(3.0925000000000002, lb=1.99, ub=4.195))
    x.append(m.Var(3.5119999999999996, lb=2.538, ub=4.486))
    x.append(m.Var(0, lb=0, ub=31.363))
    x.append(m.Var(0, lb=0, ub=25.053))
    x.append(m.Var(0, lb=0, ub=35.613))
    x.append(m.Var(0, lb=0, ub=25.05))
    x.append(m.Var(0, lb=0, ub=38.03))
    x.append(m.Var(0, lb=0, ub=23.22))
    x.append(m.Var(0, lb=0, ub=30.043))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(3.233*x[13] + 1.048*x[15] + 4.356*x[16] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(2.842*x[13] + 4.195*x[15] + 1.99*x[16] - x[6]*(x[0] + x[1]) == 0)
    m.Equation(4.486*x[13] + 2.538*x[15] + 4.077*x[16] - x[7]*(x[0] + x[1]) == 0)
    m.Equation(3.233*x[14] + 4.356*x[17] - x[8]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(2.842*x[14] + 1.99*x[17] - x[9]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(4.486*x[14] + 4.077*x[17] - x[10]*(x[2] + x[3] + x[4]) == 0)
    m.Equation(1.9179999999999997*x[12] - 2.438*x[0] - 2.438*x[2] + x[5]*x[0] + x[8]*x[2] <= 0)
    m.Equation(x[6]*x[0] - 3.6*x[0] - 3.6*x[2] - 1.61*x[12] + x[9]*x[2] <= 0)
    m.Equation(0.29700000000000015*x[12] - 3.78*x[0] - 3.78*x[2] + x[7]*x[0] + x[10]*x[2] <= 0)
    m.Equation(x[8]*x[3] - 4.508*x[3] - 1.3290000000000002*x[11] <= 0)
    m.Equation(1.6600000000000001*x[11] - 2.34*x[3] + x[9]*x[3] <= 0)
    m.Equation(x[10]*x[3] - 4.242*x[3] - 0.657*x[11] <= 0)
    m.Equation(x[5]*x[1] - 3.003*x[1] - 3.003*x[4] + x[8]*x[4] <= 0)
    m.Equation(x[6]*x[1] - 3.132*x[1] - 3.132*x[4] + x[9]*x[4] <= 0)
    m.Equation(x[7]*x[1] - 3.975*x[1] - 3.975*x[4] + x[10]*x[4] <= 0)
    m.Equation(x[13] - 35.613*x[18] <= 0)
    m.Equation(x[14] - 25.05*x[19] <= 0)
    m.Equation(x[15] - 38.03*x[20] <= 0)
    m.Equation(x[16] - 23.22*x[21] <= 0)
    m.Equation(x[17] - 30.043*x[22] <= 0)
    m.Equation(x[0] - 60.332*x[23] <= 0)
    m.Equation(x[1] - 18.602*x[24] <= 0)
    m.Equation(x[2] - 37.122*x[25] <= 0)
    m.Equation(x[3] - 38.436*x[26] <= 0)
    m.Equation(x[4] - 24.648*x[27] <= 0)
    m.Equation(x[11] - 31.363*x[28] <= 0)
    m.Equation(x[12] - 25.053*x[29] <= 0)
    m.Equation(x[11] <= 10.001)
    m.Equation(x[13] + x[14] <= 36.711)
    m.Equation(x[15] <= 34.672)
    m.Equation(x[12] + x[16] + x[17] <= 40.138)
    m.Equation(x[0] + x[2] + x[12] <= 45.367)
    m.Equation(x[3] + x[11] <= 36.03)
    m.Equation(x[1] + x[4] <= 22.878)
    m.Equation(x[13] - x[0] - x[1] + x[15] + x[16] == 0)
    m.Equation(x[14] - x[2] - x[3] - x[4] + x[17] == 0)
    m.Equation(x[13] + x[15] + x[16] <= 61.418)
    m.Equation(x[14] + x[17] <= 38.747)
    m.Minimize(4.315*x[13] - 9.419*x[0] - 9.183*x[1] - 9.419*x[2] - 8.946*x[3] - 9.183*x[4] - 4.3069999999999995*x[11]
        - 4.8950000000000005*x[12] + 4.315*x[14] + 6.084*x[15] + 4.524*x[16] + 4.524*x[17] + 20.466*x[18]
        + 10.294*x[19] + 19.781*x[20] + 21.483*x[21] + 2.762*x[22] + 2.818*x[23] + 14.657*x[24]
        + 24.451*x[25] + 4.769*x[26] + 14.72*x[27] + 4.031*x[28] + 11.658*x[29])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
