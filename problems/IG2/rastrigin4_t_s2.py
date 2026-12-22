"""rastrigin4_t_s2

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: rastrigin4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       rastrigin4_t_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-5.223509157386636, lb=-6.008, ub=1.634))
    x.append(m.Var(2.6191495819753383, lb=0.49, ub=8.853))
    x.append(m.Var(-5.651207779088659, lb=-6.656, ub=1.178))
    x.append(m.Var(4.311020272792232, lb=1.138, ub=7.439))
    m.Minimize((x[0] - 0.747)**2 - 10*m.cos(6.283185307179586*(x[0] - 0.747)) + (x[1] - 1.788)**2
        - 10*m.cos(6.283185307179586*(x[1] - 1.788)) + (x[2] + 0.198)**2
        - 10*m.cos(6.283185307179586*(x[2] + 0.198)) + (x[3] - 2.697)**2
        - 10*m.cos(6.283185307179586*(x[3] - 2.697)) + 40)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
