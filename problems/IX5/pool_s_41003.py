"""pool_s_41003

Set:          IX5, Pooling networks with on/off pipelines
Application:  pooling network with pipeline on/off decisions
Type:         MINLP, minimize
Solver size:  55 variables (12 integer), 33 equations, 27 slacks
Model:        28 variables, 33 constraints (6 equalities), 101 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -614.24090295, optimal (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41003.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0, lb=0, ub=22.167))
    x.append(m.Var(0, lb=0, ub=16.318))
    x.append(m.Var(0, lb=0, ub=72.721))
    x.append(m.Var(0, lb=0, ub=61.535))
    x.append(m.Var(2.8195, lb=0.641, ub=4.998))
    x.append(m.Var(2.643, lb=0.88, ub=4.406))
    x.append(m.Var(2.8195, lb=0.641, ub=4.998))
    x.append(m.Var(2.643, lb=0.88, ub=4.406))
    x.append(m.Var(0, lb=0, ub=44.593))
    x.append(m.Var(0, lb=0, ub=32.855))
    x.append(m.Var(0, lb=0, ub=26.691))
    x.append(m.Var(0, lb=0, ub=25.141))
    x.append(m.Var(0, lb=0, ub=50.123))
    x.append(m.Var(0, lb=0, ub=33.73))
    x.append(m.Var(0, lb=0, ub=18.224))
    x.append(m.Var(0, lb=0, ub=25.08))
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(12)]
    m.Equation(0.641*x[8] + 2.475*x[10] + 4.998*x[12] - x[4]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(4.406*x[8] + 0.88*x[10] + 3.03*x[12] - x[5]*(x[0] + x[1] + x[2]) == 0)
    m.Equation(1.948*x[9] + 2.475*x[11] - x[6]*x[3] == 0)
    m.Equation(4.265*x[9] + 0.88*x[11] - x[7]*x[3] == 0)
    m.Equation(1.6540000000000004*x[14] - 3.344*x[0] - 0.8689999999999998*x[13] + x[4]*x[0] <= 0)
    m.Equation(0.589*x[14] - 2.441*x[0] - 1.561*x[13] + x[5]*x[0] <= 0)
    m.Equation(x[4]*x[1] - 3.324*x[1] <= 0)
    m.Equation(x[5]*x[1] - 2.202*x[1] <= 0)
    m.Equation(2.285*x[15] - 2.713*x[2] - 2.713*x[3] + x[4]*x[2] + x[6]*x[3] <= 0)
    m.Equation(x[5]*x[2] - 3.101*x[2] - 3.101*x[3] - 0.07100000000000017*x[15] + x[7]*x[3] <= 0)
    m.Equation(x[8] - 44.593*x[16] <= 0)
    m.Equation(x[9] - 32.855*x[17] <= 0)
    m.Equation(x[10] - 26.691*x[18] <= 0)
    m.Equation(x[11] - 25.141*x[19] <= 0)
    m.Equation(x[12] - 50.123*x[20] <= 0)
    m.Equation(x[0] - 22.167*x[21] <= 0)
    m.Equation(x[1] - 16.318*x[22] <= 0)
    m.Equation(x[2] - 72.721*x[23] <= 0)
    m.Equation(x[3] - 61.535*x[24] <= 0)
    m.Equation(x[13] - 33.73*x[25] <= 0)
    m.Equation(x[14] - 18.224*x[26] <= 0)
    m.Equation(x[15] - 25.08*x[27] <= 0)
    m.Equation(x[8] <= 37.093)
    m.Equation(x[9] <= 37.123)
    m.Equation(x[10] + x[11] + x[13] <= 44.838)
    m.Equation(x[12] + x[14] + x[15] <= 40.815)
    m.Equation(x[0] + x[13] + x[14] <= 50.588)
    m.Equation(x[1] <= 10.001)
    m.Equation(x[2] + x[3] + x[15] <= 115.504)
    m.Equation(x[8] - x[0] - x[1] - x[2] + x[10] + x[12] == 0)
    m.Equation(x[9] - x[3] + x[11] == 0)
    m.Equation(x[8] + x[10] + x[12] <= 75.272)
    m.Equation(x[9] + x[11] <= 63.729)
    m.Minimize(5.998*x[8] - 12.074*x[0] - 10.582*x[1] - 10.303*x[2] - 10.303*x[3] + 4.879*x[9] + 7.464*x[10]
        + 7.464*x[11] + 4.038*x[12] - 4.609999999999999*x[13] - 8.036*x[14] - 6.265000000000001*x[15]
        + 20.418*x[16] + 9.916*x[17] + 4.279*x[18] + 22.861*x[19] + 22.987*x[20] + 24.059*x[21]
        + 24.192*x[22] + 6.374*x[23] + 24.516*x[24] + 7.35*x[25] + 18.792*x[26] + 6.227*x[27])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
