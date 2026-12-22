"""hartmann6_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: hartmann6
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 0 equations, 0 slacks
Model:        6 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp
Reference:    -3.32236801142, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       hartmann6_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.36372039679811063, lb=0, ub=1))
    x.append(m.Var(0.6683603658087839, lb=0, ub=1))
    x.append(m.Var(0.5102364717224116, lb=0, ub=1))
    x.append(m.Var(0.4443725437681669, lb=0, ub=1))
    x.append(m.Var(0.4341028111460762, lb=0, ub=1))
    x.append(m.Var(0.9159566775759177, lb=0, ub=1))
    m.Minimize(-m.exp(-(10*(x[0] - 0.1312)**2) - 3*(x[1] - 0.1696)**2 - 17*(x[2] - 0.5569)**2 - 3.5*(x[3] - 0.0124)**2
        - 1.7*(x[4] - 0.8283)**2 - 8*(x[5] - 0.5886)**2)
        - 1.2*m.exp(-(0.05*(x[0] - 0.2329)**2) - 10*(x[1] - 0.4135)**2 - 17*(x[2] - 0.8307)**2 - 0.1*(x[3] - 0.3736)**2
        - 8*(x[4] - 0.1004)**2 - 14*(x[5] - 0.9991)**2)
        - 3*m.exp(-(3*(x[0] - 0.2348)**2) - 3.5*(x[1] - 0.1451)**2 - 1.7*(x[2] - 0.3522)**2 - 10*(x[3] - 0.2883)**2
        - 17*(x[4] - 0.3047)**2 - 8*(x[5] - 0.665)**2)
        - 3.2*m.exp(-(17*(x[0] - 0.4047)**2) - 8*(x[1] - 0.8828)**2 - 0.05*(x[2] - 0.8732)**2 - 10*(x[3] - 0.5743)**2
        - 0.1*(x[4] - 0.1091)**2 - 14*(x[5] - 0.0381)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
