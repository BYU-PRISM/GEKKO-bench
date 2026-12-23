"""pool_s_41018_fx_s0

Set:          IP1, Pooling networks with fixed pipelines
Application:  pooling network with pipeline decisions fixed
Type:         NLP, minimize
Solver size:  23 variables (0 integer), 18 equations, 10 slacks
Model:        13 variables, 18 constraints (8 equalities), 47 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -403.987907, optimal (SCIP 10.0.2 proved optimum of the parent IX5 network)
Checked:      model equals the source; same answer
Source:       pool_s_41018_fx_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=0, ub=55.391))
    x.append(m.Var(0, lb=0, ub=52.425))
    x.append(m.Var(2.6275, lb=1.187, ub=4.068))
    x.append(m.Var(3.283, lb=1.607, ub=4.959))
    x.append(m.Var(2.7285000000000004, lb=0.73, ub=4.727))
    x.append(m.Var(2.6275, lb=1.187, ub=4.068))
    x.append(m.Var(3.283, lb=1.607, ub=4.959))
    x.append(m.Var(2.7285000000000004, lb=0.73, ub=4.727))
    x.append(m.Var(0, lb=0, ub=36.595))
    x.append(m.Var(0, lb=0, ub=35.179))
    x.append(m.Var(0, lb=0, ub=32.562))
    x.append(m.Var(0, lb=0, ub=23.608))
    x.append(m.Var(0, lb=0, ub=27.244))
    m.Equation(1.291*x[8] + 1.752*x[9] + 1.187*x[11] - x[2]*x[0] == 0)
    m.Equation(1.909*x[8] + 4.959*x[9] + 2.849*x[11] - x[3]*x[0] == 0)
    m.Equation(2.568*x[8] + 0.73*x[9] + 4.727*x[11] - x[4]*x[0] == 0)
    m.Equation(4.068*x[10] + 1.187*x[12] - x[5]*x[1] == 0)
    m.Equation(1.607*x[10] + 2.849*x[12] - x[6]*x[1] == 0)
    m.Equation(4.47*x[10] + 4.727*x[12] - x[7]*x[1] == 0)
    m.Equation(x[2]*x[0] - 2.269*x[0] - 2.269*x[1] + x[5]*x[1] <= 0)
    m.Equation(x[3]*x[0] - 3.112*x[0] - 3.112*x[1] + x[6]*x[1] <= 0)
    m.Equation(x[4]*x[0] - 3.319*x[0] - 3.319*x[1] + x[7]*x[1] <= 0)
    m.Equation(x[8] <= 23.179)
    m.Equation(x[9] <= 24.825)
    m.Equation(x[10] <= 28.012)
    m.Equation(x[11] + x[12] <= 30.999)
    m.Equation(x[0] + x[1] <= 106.962)
    m.Equation(x[8] - x[0] + x[9] + x[11] == 0)
    m.Equation(x[10] - x[1] + x[12] == 0)
    m.Equation(x[8] + x[9] + x[11] <= 59.89)
    m.Equation(x[10] + x[12] <= 56.45)
    m.Minimize(7.894*x[8] - 10.618*x[0] - 10.618*x[1] + 6.048*x[9] + 4.712*x[10] + 6.179*x[11] + 6.179*x[12] + 75.501)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
