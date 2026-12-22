"""pool_s_41009_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  31 variables (0 integer), 25 equations, 17 slacks
Model:        14 variables, 25 constraints (8 equalities), 52 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -280.786892, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; feasible, worse than the reference
Source:       pool_s_41009_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=26.358))
    x.append(m.Var(0, lb=0, ub=23.917))
    x.append(m.Var(0, lb=0, ub=56.453))
    x.append(m.Var(2.2115, lb=0.697, ub=3.726))
    x.append(m.Var(3.0380000000000003, lb=1.871, ub=4.205))
    x.append(m.Var(3.0735, lb=1.259, ub=4.888))
    x.append(m.Var(2.2115, lb=0.697, ub=3.726))
    x.append(m.Var(3.0380000000000003, lb=1.871, ub=4.205))
    x.append(m.Var(3.0735, lb=1.259, ub=4.888))
    x.append(m.Var(0, lb=0, ub=35.177))
    x.append(m.Var(0, lb=0, ub=30.455))
    x.append(m.Var(0, lb=0, ub=36.728))
    x.append(m.Var(0, lb=0, ub=30.83))
    x.append(m.Var(0, lb=0, ub=30.523))
    m.Equation(0.697*x[10] + 0.947*x[12] - x[3]*x[0] == 0)
    m.Equation(1.871*x[10] + 1.964*x[12] - x[4]*x[0] == 0)
    m.Equation(4.888*x[10] + 4.375*x[12] - x[5]*x[0] == 0)
    m.Equation(0.697*x[11] + 0.947*x[13] - x[6]*(x[1] + x[2]) == 0)
    m.Equation(1.871*x[11] + 1.964*x[13] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(4.888*x[11] + 4.375*x[13] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(1.004*x[9] - 2.722*x[1] + x[6]*x[1] <= 0)
    m.Equation(x[7]*x[1] - 2.176*x[1] - 0.058000000000000274*x[9] <= 0)
    m.Equation(x[8]*x[1] - 4.423*x[1] - 0.4980000000000002*x[9] <= 0)
    m.Equation(x[3]*x[0] - 0.806*x[0] <= 0)
    m.Equation(x[4]*x[0] - 2.035*x[0] <= 0)
    m.Equation(x[5]*x[0] - 4.757*x[0] <= 0)
    m.Equation(x[6]*x[2] - 1.239*x[2] <= 0)
    m.Equation(x[7]*x[2] - 2.437*x[2] <= 0)
    m.Equation(x[8]*x[2] - 4.745*x[2] <= 0)
    m.Equation(x[9] <= 10.001)
    m.Equation(x[10] + x[11] <= 38.859)
    m.Equation(x[12] + x[13] <= 34.41)
    m.Equation(x[1] + x[9] <= 16.211)
    m.Equation(x[0] <= 16.454)
    m.Equation(x[2] <= 47.299)
    m.Equation(x[10] - x[0] + x[12] == 0)
    m.Equation(x[11] - x[1] - x[2] + x[13] == 0)
    m.Equation(x[10] + x[12] <= 15.474)
    m.Equation(x[11] + x[13] <= 54.961)
    m.Minimize(6.345*x[10] - 11.859*x[0] - 10.117*x[1] - 10.897*x[2] - 5.184000000000001*x[9] + 6.345*x[11]
        + 6.499*x[12] + 6.499*x[13] + 90.472)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
