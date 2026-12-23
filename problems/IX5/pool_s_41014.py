"""pool_s_41014

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  52 variables (11 integer), 32 equations, 26 slacks
Model:        26 variables, 32 constraints (6 equalities), 96 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -503.279746124, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41014.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=64.434))
    x.append(m.Var(0, lb=0, ub=90.445))
    x.append(m.Var(2.8185000000000002, lb=1.014, ub=4.623))
    x.append(m.Var(3.042, lb=1.904, ub=4.18))
    x.append(m.Var(2.8185000000000002, lb=1.014, ub=4.623))
    x.append(m.Var(3.042, lb=1.904, ub=4.18))
    x.append(m.Var(0, lb=0, ub=32.676))
    x.append(m.Var(0, lb=0, ub=25.447))
    x.append(m.Var(0, lb=0, ub=20.168))
    x.append(m.Var(0, lb=0, ub=36.402))
    x.append(m.Var(0, lb=0, ub=38.022))
    x.append(m.Var(0, lb=0, ub=29.423))
    x.append(m.Var(0, lb=0, ub=21.988))
    x.append(m.Var(0, lb=0, ub=29.67))
    x.append(m.Var(0, lb=0, ub=31.315))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(11)]
    m.Equation(1.014*x[6] + 4.623*x[8] + 3.216*x[10] + 1.668*x[12] - x[2]*x[0] == 0)
    m.Equation(4.18*x[6] + 3.348*x[8] + 2.447*x[10] + 1.904*x[12] - x[3]*x[0] == 0)
    m.Equation(1.014*x[7] + 4.623*x[9] + 3.216*x[11] + 1.668*x[13] - x[4]*x[1] == 0)
    m.Equation(4.18*x[7] + 3.348*x[9] + 2.447*x[11] + 1.904*x[13] - x[5]*x[1] == 0)
    m.Equation(x[4]*x[1] - 2.768*x[1] <= 0)
    m.Equation(x[5]*x[1] - 3.275*x[1] <= 0)
    m.Equation(x[2]*x[0] - 2.542*x[0] <= 0)
    m.Equation(x[3]*x[0] - 4.154*x[0] <= 0)
    m.Equation(x[6] - 32.676*x[15] <= 0)
    m.Equation(x[7] - 25.447*x[16] <= 0)
    m.Equation(x[8] - 20.168*x[17] <= 0)
    m.Equation(x[9] - 36.402*x[18] <= 0)
    m.Equation(x[10] - 38.022*x[19] <= 0)
    m.Equation(x[11] - 29.423*x[20] <= 0)
    m.Equation(x[12] - 21.988*x[21] <= 0)
    m.Equation(x[13] - 29.67*x[22] <= 0)
    m.Equation(x[0] - 64.434*x[23] <= 0)
    m.Equation(x[1] - 90.445*x[24] <= 0)
    m.Equation(x[14] - 31.315*x[25] <= 0)
    m.Equation(x[6] + x[7] <= 36.308)
    m.Equation(x[8] + x[9] <= 44.7)
    m.Equation(x[10] + x[11] <= 10.001)
    m.Equation(x[12] + x[13] + x[14] <= 35.257)
    m.Equation(x[1] <= 67.838)
    m.Equation(x[0] <= 51.612)
    m.Equation(x[14] <= 16.252)
    m.Equation(x[6] - x[0] + x[8] + x[10] + x[12] == 0)
    m.Equation(x[7] - x[1] + x[9] + x[11] + x[13] == 0)
    m.Equation(x[6] + x[8] + x[10] + x[12] <= 39.72)
    m.Equation(x[7] + x[9] + x[11] + x[13] <= 56.545)
    m.Equation(-(0.01100000000000012*x[14]) <= 0)
    m.Equation(-(0.1299999999999999*x[14]) <= 0)
    m.Minimize(6.533*x[6] - 10.896*x[0] - 10.766*x[1] + 6.533*x[7] + 3.465*x[8] + 3.465*x[9] + 6.084*x[10]
        + 6.084*x[11] + 7.508*x[12] + 7.508*x[13] - 6.242*x[14] + 20.743*x[15] + 7.469*x[16]
        + 18.695*x[17] + 23.992*x[18] + 23.03*x[19] + 3.9*x[20] + 11.985*x[21] + 5.995*x[22]
        + 12.589*x[23] + 7.542*x[24] + 19.676*x[25])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
