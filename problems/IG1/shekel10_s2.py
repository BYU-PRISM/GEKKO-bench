"""shekel10_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: shekel10
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    -10.5364098167, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       shekel10_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(2.495288706404656, lb=0, ub=10))
    x.append(m.Var(9.188501867259715, lb=0, ub=10))
    x.append(m.Var(3.9362567115336446, lb=0, ub=10))
    x.append(m.Var(1.6850285472040072, lb=0, ub=10))
    m.Minimize(-(1/((x[0] - 4)**2 + (x[1] - 4)**2 + (x[2] - 4)**2 + (x[3] - 4)**2 + 0.1))
        - 1/((x[0] - 1)**2 + (x[1] - 1)**2 + (x[2] - 1)**2 + (x[3] - 1)**2 + 0.2)
        - 1/((x[0] - 8)**2 + (x[1] - 8)**2 + (x[2] - 8)**2 + (x[3] - 8)**2 + 0.2)
        - 1/((x[0] - 6)**2 + (x[1] - 6)**2 + (x[2] - 6)**2 + (x[3] - 6)**2 + 0.4)
        - 1/((x[0] - 3)**2 + (x[1] - 7)**2 + (x[2] - 3)**2 + (x[3] - 7)**2 + 0.4)
        - 1/((x[0] - 2)**2 + (x[1] - 9)**2 + (x[2] - 2)**2 + (x[3] - 9)**2 + 0.6)
        - 1/((x[0] - 5)**2 + (x[1] - 5)**2 + (x[2] - 3)**2 + (x[3] - 3)**2 + 0.3)
        - 1/((x[0] - 8)**2 + (x[1] - 1)**2 + (x[2] - 8)**2 + (x[3] - 1)**2 + 0.7)
        - 1/((x[0] - 6)**2 + (x[1] - 2)**2 + (x[2] - 6)**2 + (x[3] - 2)**2 + 0.5)
        - 1/((x[0] - 7)**2 + (x[1] - 3.6)**2 + (x[2] - 7)**2 + (x[3] - 3.6)**2 + 0.5))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
