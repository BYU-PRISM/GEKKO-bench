"""pool_s_41019

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  63 variables (13 integer), 39 equations, 31 slacks
Model:        32 variables, 39 constraints (8 equalities), 122 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -442.45415451, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41019.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=60.44))
    x.append(m.Var(0, lb=0, ub=17.936))
    x.append(m.Var(0, lb=0, ub=78.928))
    x.append(m.Var(2.297, lb=1.612, ub=2.982))
    x.append(m.Var(3.187, lb=2.469, ub=3.905))
    x.append(m.Var(2.947, lb=1.026, ub=4.868))
    x.append(m.Var(2.297, lb=1.612, ub=2.982))
    x.append(m.Var(3.187, lb=2.469, ub=3.905))
    x.append(m.Var(2.947, lb=1.026, ub=4.868))
    x.append(m.Var(0, lb=0, ub=39.78))
    x.append(m.Var(0, lb=0, ub=22.779))
    x.append(m.Var(0, lb=0, ub=36.114))
    x.append(m.Var(0, lb=0, ub=31.157))
    x.append(m.Var(0, lb=0, ub=33.663))
    x.append(m.Var(0, lb=0, ub=25.893))
    x.append(m.Var(0, lb=0, ub=15.256))
    x.append(m.Var(0, lb=0, ub=16.2))
    x.append(m.Var(0, lb=0, ub=31.616))
    x.append(m.Var(0, lb=0, ub=25.32))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(13)]
    m.Equation(2.982*x[9] + 1.612*x[11] - x[3]*x[0] == 0)
    m.Equation(2.469*x[9] + 3.149*x[11] - x[4]*x[0] == 0)
    m.Equation(3.018*x[9] + 3.322*x[11] - x[5]*x[0] == 0)
    m.Equation(2.982*x[10] + 1.612*x[12] + 1.734*x[13] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(2.469*x[10] + 3.149*x[12] + 3.905*x[13] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(3.018*x[10] + 3.322*x[12] + 1.026*x[13] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(x[3]*x[0] - 2.338*x[0] - 2.338*x[1] - 0.726*x[17] - 0.6040000000000001*x[18] + x[6]*x[1] <= 0)
    m.Equation(0.4979999999999998*x[18] - 3.407*x[0] - 3.407*x[1] - 0.258*x[17] + x[4]*x[0] + x[7]*x[1] <= 0)
    m.Equation(0.5990000000000002*x[17] - 2.723*x[0] - 2.723*x[1] - 1.6969999999999998*x[18] + x[5]*x[0] + x[8]*x[1] <= 0)
    m.Equation(0.5579999999999998*x[16] - 2.1*x[2] + x[6]*x[2] <= 0)
    m.Equation(x[7]*x[2] - 3.304*x[2] - 0.09799999999999986*x[16] <= 0)
    m.Equation(2.4370000000000003*x[16] - 2.431*x[2] + x[8]*x[2] <= 0)
    m.Equation(x[9] - 39.78*x[19] <= 0)
    m.Equation(x[10] - 22.779*x[20] <= 0)
    m.Equation(x[11] - 36.114*x[21] <= 0)
    m.Equation(x[12] - 31.157*x[22] <= 0)
    m.Equation(x[13] - 33.663*x[23] <= 0)
    m.Equation(x[0] - 60.44*x[24] <= 0)
    m.Equation(x[1] - 17.936*x[25] <= 0)
    m.Equation(x[2] - 78.928*x[26] <= 0)
    m.Equation(x[14] - 25.893*x[27] <= 0)
    m.Equation(x[15] - 15.256*x[28] <= 0)
    m.Equation(x[16] - 16.2*x[29] <= 0)
    m.Equation(x[17] - 31.616*x[30] <= 0)
    m.Equation(x[18] - 25.32*x[31] <= 0)
    m.Equation(x[9] + x[10] + x[14] <= 49.809)
    m.Equation(x[15] + x[16] <= 10.001)
    m.Equation(x[11] + x[12] + x[17] <= 51.486)
    m.Equation(x[13] + x[18] <= 39.251)
    m.Equation(x[0] + x[1] + x[17] + x[18] <= 67.457)
    m.Equation(x[14] + x[15] <= 10.001)
    m.Equation(x[2] + x[16] <= 46.672)
    m.Equation(x[9] - x[0] + x[11] == 0)
    m.Equation(x[10] - x[1] - x[2] + x[12] + x[13] == 0)
    m.Equation(x[9] + x[11] <= 51.126)
    m.Equation(x[10] + x[12] + x[13] <= 48.975)
    m.Equation(0.5640000000000001*x[14] + 0.23999999999999977*x[15] <= 0)
    m.Equation(0.11699999999999999*x[14] + 0.8540000000000001*x[15] <= 0)
    m.Equation(0.7749999999999999*x[14] + 2.6250000000000004*x[15] <= 0)
    m.Minimize(5.372*x[9] - 10.53*x[0] - 10.53*x[1] - 12.226*x[2] + 5.372*x[10] + 6.38*x[11] + 6.38*x[12]
        + 7.208*x[13] - 6.436*x[14] - 7.502*x[15] - 7.920000000000001*x[16] - 4.1499999999999995*x[17]
        - 3.321999999999999*x[18] + 2.612*x[19] + 22.119*x[20] + 14.472*x[21] + 14.337*x[22]
        + 20.561*x[23] + 21.807*x[24] + 3.307*x[25] + 17.62*x[26] + 3.585*x[27] + 2.842*x[28]
        + 4.413*x[29] + 16.627*x[30] + 20.72*x[31])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
