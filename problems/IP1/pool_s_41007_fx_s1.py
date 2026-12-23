"""pool_s_41007_fx_s1

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  27 variables (0 integer), 21 equations, 15 slacks
Model:        12 variables, 21 constraints (6 equalities), 45 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -468.415191573, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41007_fx_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(62.159, lb=0, ub=72.697))
    x.append(m.Var(34.144, lb=0, ub=51.502))
    x.append(m.Var(2.95349561608134, lb=0.907, ub=3.658))
    x.append(m.Var(3.47984259721038, lb=0.994, ub=4.419))
    x.append(m.Var(2.963079223289597, lb=0.907, ub=3.658))
    x.append(m.Var(2.856504334582943, lb=0.994, ub=4.419))
    x.append(m.Var(21.359, lb=0, ub=30.149))
    x.append(m.Var(15.775, lb=0, ub=33.495))
    x.append(m.Var(8.625, lb=0, ub=21.693))
    x.append(m.Var(25.025, lb=0, ub=31.277))
    x.append(m.Var(25.519, lb=0, ub=39.783))
    x.append(m.Var(0, lb=0, ub=17.673))
    m.Equation(2.076*x[6] + 3.024*x[7] + 3.658*x[9] - x[2]*x[0] == 0)
    m.Equation(2.779*x[6] + 4.419*x[7] + 3.486*x[9] - x[3]*x[0] == 0)
    m.Equation(0.907*x[8] + 3.658*x[10] - x[4]*x[1] == 0)
    m.Equation(0.994*x[8] + 3.486*x[10] - x[5]*x[1] == 0)
    m.Equation(x[2]*x[0] - 3.158*x[0] <= 0)
    m.Equation(x[3]*x[0] - 3.567*x[0] <= 0)
    m.Equation(x[4]*x[1] - 3.27*x[1] <= 0)
    m.Equation(x[5]*x[1] - 3.143*x[1] <= 0)
    m.Equation(x[6] <= 22.109)
    m.Equation(x[7] <= 18.375)
    m.Equation(x[8] + x[11] <= 11.64)
    m.Equation(x[9] + x[10] <= 70.492)
    m.Equation(x[0] <= 69.824)
    m.Equation(x[1] <= 46.917)
    m.Equation(x[11] <= 10.001)
    m.Equation(x[6] - x[0] + x[7] + x[9] == 0)
    m.Equation(x[8] - x[1] + x[10] == 0)
    m.Equation(x[6] + x[7] + x[9] <= 79.898)
    m.Equation(x[8] + x[10] <= 35.508)
    m.Equation(-(1.338*x[11]) <= 0)
    m.Equation(-(2.0300000000000002*x[11]) <= 0)
    m.Minimize(6.533*x[6] - 10.451*x[0] - 10.422*x[1] + 3.895*x[7] + 8.856*x[8] + 4.987*x[9] + 4.987*x[10]
        - 2.333*x[11] + 91.065)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
