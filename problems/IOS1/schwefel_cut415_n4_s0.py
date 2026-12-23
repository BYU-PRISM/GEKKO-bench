"""schwefel_cut415_n4_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: schwefel
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric sqrt; nonsmooth
Reference:    17.9080323158, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       schwefel_cut415_n4_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(39.236746899381615, lb=-500, ub=415))
    x.append(m.Var(21.953343418089673, lb=-415, ub=500))
    x.append(m.Var(-415.2589403981501, lb=-500, ub=415))
    x.append(m.Var(187.2194694023342, lb=-415, ub=500))
    m.Minimize(x[1]*m.sin(m.sqrt(m.abs(x[1]))) - x[0]*m.sin(m.sqrt(m.abs(x[0]))) - x[2]*m.sin(m.sqrt(m.abs(x[2])))
        + x[3]*m.sin(m.sqrt(m.abs(x[3]))) + 1675.9315490897357)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
