"""pool_s_41010_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  29 variables (0 integer), 21 equations, 15 slacks
Model:        14 variables, 21 constraints (6 equalities), 54 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -333.119068439, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41010_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=25.603))
    x.append(m.Var(0, lb=0, ub=42.262))
    x.append(m.Var(0, lb=0, ub=20.952))
    x.append(m.Var(0, lb=0, ub=32.596))
    x.append(m.Var(3.063, lb=1.338, ub=4.788))
    x.append(m.Var(2.6355, lb=0.773, ub=4.498))
    x.append(m.Var(3.063, lb=1.338, ub=4.788))
    x.append(m.Var(2.6355, lb=0.773, ub=4.498))
    x.append(m.Var(0, lb=0, ub=39.728))
    x.append(m.Var(0, lb=0, ub=30.445))
    x.append(m.Var(0, lb=0, ub=30.004))
    x.append(m.Var(0, lb=0, ub=20.429))
    x.append(m.Var(0, lb=0, ub=18.872))
    x.append(m.Var(0, lb=0, ub=23.583))
    m.Equation(2.406*x[8] + 1.338*x[9] - x[4]*(x[0] + x[1]) == 0)
    m.Equation(2.725*x[8] + 0.773*x[9] - x[5]*(x[0] + x[1]) == 0)
    m.Equation(1.338*x[10] + 2.877*x[11] - x[6]*(x[2] + x[3]) == 0)
    m.Equation(0.773*x[10] + 4.498*x[11] - x[7]*(x[2] + x[3]) == 0)
    m.Equation(0.2200000000000002*x[12] - 2.186*x[0] + x[4]*x[0] <= 0)
    m.Equation(0.30600000000000005*x[12] - 2.419*x[0] + x[5]*x[0] <= 0)
    m.Equation(x[6]*x[2] - 1.922*x[2] <= 0)
    m.Equation(x[7]*x[2] - 2.087*x[2] <= 0)
    m.Equation(2.8160000000000003*x[13] - 1.972*x[1] - 1.972*x[3] + x[4]*x[1] + x[6]*x[3] <= 0)
    m.Equation(0.7489999999999999*x[13] - 1.917*x[1] - 1.917*x[3] + x[5]*x[1] + x[7]*x[3] <= 0)
    m.Equation(x[8] + x[12] <= 26.546)
    m.Equation(x[13] <= 10.001)
    m.Equation(x[9] + x[10] <= 40.72)
    m.Equation(x[11] <= 12.847)
    m.Equation(x[0] + x[12] <= 25.335)
    m.Equation(x[2] <= 12.02)
    m.Equation(x[1] + x[3] + x[13] <= 53.515)
    m.Equation(x[8] - x[0] - x[1] + x[9] == 0)
    m.Equation(x[10] - x[2] - x[3] + x[11] == 0)
    m.Equation(x[8] + x[9] <= 28.305)
    m.Equation(x[10] + x[11] <= 43.823)
    m.Minimize(5.855*x[8] - 12.227*x[0] - 13.203*x[1] - 14.037*x[2] - 13.203*x[3] + 9.211*x[9] + 9.211*x[10]
        + 4.65*x[11] - 6.372*x[12] - 8.466999999999999*x[13] + 141.378)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
