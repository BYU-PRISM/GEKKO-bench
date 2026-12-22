"""pool_m_42005_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  51 variables (0 integer), 38 equations, 26 slacks
Model:        25 variables, 38 constraints (12 equalities), 101 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -876.878424479, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_m_42005_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=82.493))
    x.append(m.Var(0, lb=0, ub=40.91))
    x.append(m.Var(0, lb=0, ub=39.582))
    x.append(m.Var(0, lb=0, ub=38.918))
    x.append(m.Var(2.2435, lb=0.579, ub=3.908))
    x.append(m.Var(2.495, lb=0.549, ub=4.441))
    x.append(m.Var(2.6115000000000004, lb=0.581, ub=4.642))
    x.append(m.Var(2.2435, lb=0.579, ub=3.908))
    x.append(m.Var(2.495, lb=0.549, ub=4.441))
    x.append(m.Var(2.6115000000000004, lb=0.581, ub=4.642))
    x.append(m.Var(2.2435, lb=0.579, ub=3.908))
    x.append(m.Var(2.495, lb=0.549, ub=4.441))
    x.append(m.Var(2.6115000000000004, lb=0.581, ub=4.642))
    x.append(m.Var(0, lb=0, ub=27.287))
    x.append(m.Var(0, lb=0, ub=18.071))
    x.append(m.Var(0, lb=0, ub=20.702))
    x.append(m.Var(0, lb=0, ub=25.926))
    x.append(m.Var(0, lb=0, ub=25.602))
    x.append(m.Var(0, lb=0, ub=30.467))
    x.append(m.Var(0, lb=0, ub=29.446))
    x.append(m.Var(0, lb=0, ub=29.401))
    x.append(m.Var(0, lb=0, ub=26.638))
    x.append(m.Var(0, lb=0, ub=27.569))
    x.append(m.Var(0, lb=0, ub=23.125))
    x.append(m.Var(0, lb=0, ub=28.724))
    m.Equation(3.109*x[21] + 0.579*x[23] - x[4]*x[0] == 0)
    m.Equation(0.8*x[21] + 0.549*x[23] - x[5]*x[0] == 0)
    m.Equation(4.642*x[21] + 4.544*x[23] - x[6]*x[0] == 0)
    m.Equation(2.962*x[20] + 0.579*x[24] - x[7]*(x[1] + x[2]) == 0)
    m.Equation(1.927*x[20] + 0.549*x[24] - x[8]*(x[1] + x[2]) == 0)
    m.Equation(3.054*x[20] + 4.544*x[24] - x[9]*(x[1] + x[2]) == 0)
    m.Equation(x[22] - x[10]*x[3] == 0)
    m.Equation(2.953*x[22] - x[11]*x[3] == 0)
    m.Equation(0.581*x[22] - x[12]*x[3] == 0)
    m.Equation(0.9620000000000002*x[13] - 2*x[3] - 0.5209999999999999*x[19] + x[10]*x[3] <= 0)
    m.Equation(1.4070000000000005*x[19] - 2.743*x[3] - 0.8159999999999998*x[13] + x[11]*x[3] <= 0)
    m.Equation(1.1959999999999997*x[13] - 1.858*x[3] + 0.32600000000000007*x[19] + x[12]*x[3] <= 0)
    m.Equation(0.8329999999999997*x[15] - 2.6*x[1] + x[7]*x[1] <= 0)
    m.Equation(1.8649999999999998*x[15] - 2.576*x[1] + x[8]*x[1] <= 0)
    m.Equation(0.2370000000000001*x[15] - 4.404*x[1] + x[9]*x[1] <= 0)
    m.Equation(0.7359999999999998*x[16] - 2.697*x[2] + x[7]*x[2] <= 0)
    m.Equation(1.9569999999999999*x[16] - 2.484*x[2] + x[8]*x[2] <= 0)
    m.Equation(0.1559999999999997*x[16] - 4.485*x[2] + x[9]*x[2] <= 0)
    m.Equation(0.10400000000000009*x[14] - 2.858*x[0] + 1.0499999999999998*x[17] - 1.858*x[18] + x[4]*x[0] <= 0)
    m.Equation(1.137*x[17] - 1.96*x[0] - 0.03299999999999992*x[14] + 0.9929999999999999*x[18] + x[5]*x[0] <= 0)
    m.Equation(x[6]*x[0] - 4.338*x[0] - 1.2840000000000003*x[14] - 0.0730000000000004*x[17] - 3.757*x[18] <= 0)
    m.Equation(x[13] + x[14] + x[20] <= 60.09)
    m.Equation(x[15] + x[16] <= 30.329)
    m.Equation(x[21] <= 26.122)
    m.Equation(x[17] <= 25.165)
    m.Equation(x[18] + x[22] <= 36.625)
    m.Equation(x[23] + x[24] <= 36.866)
    m.Equation(x[19] <= 10.001)
    m.Equation(x[3] + x[13] + x[19] <= 56.688)
    m.Equation(x[1] + x[15] <= 39.123)
    m.Equation(x[2] + x[16] <= 33.257)
    m.Equation(x[0] + x[14] + x[17] + x[18] <= 96.529)
    m.Equation(x[21] - x[0] + x[23] == 0)
    m.Equation(x[20] - x[1] - x[2] + x[24] == 0)
    m.Equation(x[22] - x[3] == 0)
    m.Equation(x[21] + x[23] <= 51.562)
    m.Equation(x[20] + x[24] <= 51.472)
    m.Equation(x[22] <= 38.879)
    m.Minimize(6.253*x[20] - 10.081*x[0] - 9.905*x[1] - 9.907*x[2] - 12.505*x[3] - 6.252000000000001*x[13]
        - 3.8279999999999994*x[14] - 6.768999999999999*x[15] - 6.771*x[16] - 6.135999999999999*x[17]
        - 1.6509999999999998*x[18] - 6.598000000000001*x[19] + 5.665*x[21] + 8.43*x[22] + 7.381*x[23]
        + 7.381*x[24] + 157.777)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
