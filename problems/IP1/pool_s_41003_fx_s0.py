"""pool_s_41003_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  26 variables (0 integer), 18 equations, 12 slacks
Model:        14 variables, 18 constraints (6 equalities), 54 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -614.240902949, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41003_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=22.167))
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
    x.append(m.Var(0, lb=0, ub=33.73))
    x.append(m.Var(0, lb=0, ub=18.224))
    x.append(m.Var(0, lb=0, ub=25.08))
    m.Equation(0.641*x[7] + 2.475*x[9] - x[3]*(x[0] + x[1]) == 0)
    m.Equation(4.406*x[7] + 0.88*x[9] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(1.948*x[8] + 2.475*x[10] - x[5]*x[2] == 0)
    m.Equation(4.265*x[8] + 0.88*x[10] - x[6]*x[2] == 0)
    m.Equation(1.6540000000000004*x[12] - 3.344*x[0] - 0.8689999999999998*x[11] + x[3]*x[0] <= 0)
    m.Equation(0.589*x[12] - 2.441*x[0] - 1.561*x[11] + x[4]*x[0] <= 0)
    m.Equation(2.285*x[13] - 2.713*x[1] - 2.713*x[2] + x[3]*x[1] + x[5]*x[2] <= 0)
    m.Equation(x[4]*x[1] - 3.101*x[1] - 3.101*x[2] - 0.07100000000000017*x[13] + x[6]*x[2] <= 0)
    m.Equation(x[7] <= 37.093)
    m.Equation(x[8] <= 37.123)
    m.Equation(x[9] + x[10] + x[11] <= 44.838)
    m.Equation(x[12] + x[13] <= 40.815)
    m.Equation(x[0] + x[11] + x[12] <= 50.588)
    m.Equation(x[1] + x[2] + x[13] <= 115.504)
    m.Equation(x[7] - x[0] - x[1] + x[9] == 0)
    m.Equation(x[8] - x[2] + x[10] == 0)
    m.Equation(x[7] + x[9] <= 75.272)
    m.Equation(x[8] + x[10] <= 63.729)
    m.Minimize(5.998*x[7] - 12.074*x[0] - 10.303*x[1] - 10.303*x[2] + 4.879*x[8] + 7.464*x[9] + 7.464*x[10]
        - 4.609999999999999*x[11] - 8.036*x[12] - 6.265000000000001*x[13] + 144.792)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
