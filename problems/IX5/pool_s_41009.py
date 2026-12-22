"""pool_s_41009

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  57 variables (11 integer), 37 equations, 29 slacks
Model:        28 variables, 37 constraints (8 equalities), 104 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -280.786895713, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41009.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=26.358))
    x.append(m.Var(0, lb=0, ub=23.917))
    x.append(m.Var(0, lb=0, ub=39.825))
    x.append(m.Var(0, lb=0, ub=56.453))
    x.append(m.Var(2.2115, lb=0.697, ub=3.726))
    x.append(m.Var(3.0380000000000003, lb=1.871, ub=4.205))
    x.append(m.Var(3.0735, lb=1.259, ub=4.888))
    x.append(m.Var(2.2115, lb=0.697, ub=3.726))
    x.append(m.Var(3.0380000000000003, lb=1.871, ub=4.205))
    x.append(m.Var(3.0735, lb=1.259, ub=4.888))
    x.append(m.Var(0, lb=0, ub=35.177))
    x.append(m.Var(0, lb=0, ub=34.036))
    x.append(m.Var(0, lb=0, ub=30.455))
    x.append(m.Var(0, lb=0, ub=36.728))
    x.append(m.Var(0, lb=0, ub=30.83))
    x.append(m.Var(0, lb=0, ub=30.523))
    x.append(m.Var(0, lb=0, ub=27.286))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(0.697*x[12] + 0.947*x[14] - x[4]*x[0] == 0)
    m.Equation(1.871*x[12] + 1.964*x[14] - x[5]*x[0] == 0)
    m.Equation(4.888*x[12] + 4.375*x[14] - x[6]*x[0] == 0)
    m.Equation(0.697*x[13] + 0.947*x[15] + 3.602*x[16] - x[7]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(1.871*x[13] + 1.964*x[15] + 4.205*x[16] - x[8]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(4.888*x[13] + 4.375*x[15] + 1.259*x[16] - x[9]*(x[1] + x[2] + x[3]) == 0)
    m.Equation(1.004*x[10] - 2.722*x[1] + x[7]*x[1] <= 0)
    m.Equation(x[8]*x[1] - 2.176*x[1] - 0.058000000000000274*x[10] <= 0)
    m.Equation(x[9]*x[1] - 4.423*x[1] - 0.4980000000000002*x[10] <= 0)
    m.Equation(2.92*x[11] - 0.806*x[0] - 0.806*x[2] + x[4]*x[0] + x[7]*x[2] <= 0)
    m.Equation(0.08299999999999974*x[11] - 2.035*x[0] - 2.035*x[2] + x[5]*x[0] + x[8]*x[2] <= 0)
    m.Equation(x[6]*x[0] - 4.757*x[0] - 4.757*x[2] - 0.8319999999999999*x[11] + x[9]*x[2] <= 0)
    m.Equation(x[7]*x[3] - 1.239*x[3] <= 0)
    m.Equation(x[8]*x[3] - 2.437*x[3] <= 0)
    m.Equation(x[9]*x[3] - 4.745*x[3] <= 0)
    m.Equation(x[12] - 30.455*x[17] <= 0)
    m.Equation(x[13] - 36.728*x[18] <= 0)
    m.Equation(x[14] - 30.83*x[19] <= 0)
    m.Equation(x[15] - 30.523*x[20] <= 0)
    m.Equation(x[16] - 27.286*x[21] <= 0)
    m.Equation(x[0] - 26.358*x[22] <= 0)
    m.Equation(x[1] - 23.917*x[23] <= 0)
    m.Equation(x[2] - 39.825*x[24] <= 0)
    m.Equation(x[3] - 56.453*x[25] <= 0)
    m.Equation(x[10] - 35.177*x[26] <= 0)
    m.Equation(x[11] - 34.036*x[27] <= 0)
    m.Equation(x[10] + x[11] <= 10.001)
    m.Equation(x[12] + x[13] <= 38.859)
    m.Equation(x[14] + x[15] <= 34.41)
    m.Equation(x[16] <= 10.001)
    m.Equation(x[1] + x[10] <= 16.211)
    m.Equation(x[0] + x[2] + x[11] <= 16.454)
    m.Equation(x[3] <= 47.299)
    m.Equation(x[12] - x[0] + x[14] == 0)
    m.Equation(x[13] - x[1] - x[2] - x[3] + x[15] + x[16] == 0)
    m.Equation(x[12] + x[14] <= 15.474)
    m.Equation(x[13] + x[15] + x[16] <= 54.961)
    m.Minimize(6.345*x[12] - 11.859*x[0] - 10.117*x[1] - 11.859*x[2] - 10.897*x[3] - 5.184000000000001*x[10]
        - 6.926*x[11] + 6.345*x[13] + 6.499*x[14] + 6.499*x[15] + 5.41*x[16] + 9.813*x[17] + 8.666*x[18]
        + 17.583*x[19] + 12.491*x[20] + 11.935*x[21] + 2.571*x[22] + 19.419*x[23] + 22.81*x[24]
        + 10.817*x[25] + 9.112*x[26] + 20.082*x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
