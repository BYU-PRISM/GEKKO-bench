"""pool_s_41007

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  46 variables (9 integer), 30 equations, 24 slacks
Model:        22 variables, 30 constraints (6 equalities), 77 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -468.415197172, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41007.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=72.697))
    x.append(m.Var(0, lb=0, ub=29.808))
    x.append(m.Var(0, lb=0, ub=51.502))
    x.append(m.Var(2.2824999999999998, lb=0.907, ub=3.658))
    x.append(m.Var(2.7064999999999997, lb=0.994, ub=4.419))
    x.append(m.Var(2.2824999999999998, lb=0.907, ub=3.658))
    x.append(m.Var(2.7064999999999997, lb=0.994, ub=4.419))
    x.append(m.Var(0, lb=0, ub=30.149))
    x.append(m.Var(0, lb=0, ub=33.495))
    x.append(m.Var(0, lb=0, ub=21.693))
    x.append(m.Var(0, lb=0, ub=31.277))
    x.append(m.Var(0, lb=0, ub=39.783))
    x.append(m.Var(0, lb=0, ub=17.673))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(9)]
    m.Equation(2.076*x[7] + 3.024*x[8] + 3.658*x[10] - x[3]*x[0] == 0)
    m.Equation(2.779*x[7] + 4.419*x[8] + 3.486*x[10] - x[4]*x[0] == 0)
    m.Equation(0.907*x[9] + 3.658*x[11] - x[5]*(x[1] + x[2]) == 0)
    m.Equation(0.994*x[9] + 3.486*x[11] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(x[3]*x[0] - 3.158*x[0] - 3.158*x[1] + x[5]*x[1] <= 0)
    m.Equation(x[4]*x[0] - 3.567*x[0] - 3.567*x[1] + x[6]*x[1] <= 0)
    m.Equation(x[5]*x[2] - 3.27*x[2] <= 0)
    m.Equation(x[6]*x[2] - 3.143*x[2] <= 0)
    m.Equation(x[7] - 30.149*x[13] <= 0)
    m.Equation(x[8] - 33.495*x[14] <= 0)
    m.Equation(x[9] - 21.693*x[15] <= 0)
    m.Equation(x[10] - 31.277*x[16] <= 0)
    m.Equation(x[11] - 39.783*x[17] <= 0)
    m.Equation(x[0] - 72.697*x[18] <= 0)
    m.Equation(x[1] - 29.808*x[19] <= 0)
    m.Equation(x[2] - 51.502*x[20] <= 0)
    m.Equation(x[12] - 17.673*x[21] <= 0)
    m.Equation(x[7] <= 22.109)
    m.Equation(x[8] <= 18.375)
    m.Equation(x[9] + x[12] <= 11.64)
    m.Equation(x[10] + x[11] <= 70.492)
    m.Equation(x[0] + x[1] <= 69.824)
    m.Equation(x[2] <= 46.917)
    m.Equation(x[12] <= 10.001)
    m.Equation(x[7] - x[0] + x[8] + x[10] == 0)
    m.Equation(x[9] - x[1] - x[2] + x[11] == 0)
    m.Equation(x[7] + x[8] + x[10] <= 79.898)
    m.Equation(x[9] + x[11] <= 35.508)
    m.Equation(-(1.338*x[12]) <= 0)
    m.Equation(-(2.0300000000000002*x[12]) <= 0)
    m.Minimize(6.533*x[7] - 10.451*x[0] - 10.451*x[1] - 10.422*x[2] + 3.895*x[8] + 8.856*x[9] + 4.987*x[10]
        + 4.987*x[11] - 2.333*x[12] + 24.823*x[13] + 23.589*x[14] + 7.787*x[15] + 2.709*x[16]
        + 11.711*x[17] + 2.966*x[18] + 19.068*x[19] + 12.967*x[20] + 4.513*x[21])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
