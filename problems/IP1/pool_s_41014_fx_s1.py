"""pool_s_41014_fx_s1

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  26 variables (0 integer), 20 equations, 14 slacks
Model:        12 variables, 20 constraints (6 equalities), 45 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -503.279739855, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41014_fx_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(38.338, lb=0, ub=64.434))
    x.append(m.Var(53.208, lb=0, ub=90.445))
    x.append(m.Var(2.4149373989253484, lb=1.014, ub=4.623))
    x.append(m.Var(3.8570352131044916, lb=1.904, ub=4.18))
    x.append(m.Var(2.7660264433919717, lb=1.014, ub=4.623))
    x.append(m.Var(3.0140448804691022, lb=1.904, ub=4.18))
    x.append(m.Var(23.456, lb=0, ub=32.676))
    x.append(m.Var(11.756, lb=0, ub=25.447))
    x.append(m.Var(14.882, lb=0, ub=20.168))
    x.append(m.Var(22.373, lb=0, ub=36.402))
    x.append(m.Var(19.079, lb=0, ub=29.67))
    x.append(m.Var(12.576, lb=0, ub=31.315))
    m.Equation(1.014*x[6] + 4.623*x[8] - x[2]*x[0] == 0)
    m.Equation(4.18*x[6] + 3.348*x[8] - x[3]*x[0] == 0)
    m.Equation(1.014*x[7] + 4.623*x[9] + 1.668*x[10] - x[4]*x[1] == 0)
    m.Equation(4.18*x[7] + 3.348*x[9] + 1.904*x[10] - x[5]*x[1] == 0)
    m.Equation(x[4]*x[1] - 2.768*x[1] <= 0)
    m.Equation(x[5]*x[1] - 3.275*x[1] <= 0)
    m.Equation(x[2]*x[0] - 2.542*x[0] <= 0)
    m.Equation(x[3]*x[0] - 4.154*x[0] <= 0)
    m.Equation(x[6] + x[7] <= 36.308)
    m.Equation(x[8] + x[9] <= 44.7)
    m.Equation(x[10] + x[11] <= 35.257)
    m.Equation(x[1] <= 67.838)
    m.Equation(x[0] <= 51.612)
    m.Equation(x[11] <= 16.252)
    m.Equation(x[6] - x[0] + x[8] == 0)
    m.Equation(x[7] - x[1] + x[9] + x[10] == 0)
    m.Equation(x[6] + x[8] <= 39.72)
    m.Equation(x[7] + x[9] + x[10] <= 56.545)
    m.Equation(-(0.01100000000000012*x[11]) <= 0)
    m.Equation(-(0.1299999999999999*x[11]) <= 0)
    m.Minimize(6.533*x[6] - 10.896*x[0] - 10.766*x[1] + 6.533*x[7] + 3.465*x[8] + 3.465*x[9] + 7.508*x[10]
        - 6.242*x[11] + 116.701)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
