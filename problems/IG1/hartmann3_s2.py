"""hartmann3_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: hartmann3
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp
Reference:    -3.86277979, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       hartmann3_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.49508119181658417, lb=0, ub=1))
    x.append(m.Var(0.11606628185584544, lb=0, ub=1))
    x.append(m.Var(0.10942187522824576, lb=0, ub=1))
    m.Minimize(-m.exp(-(3*(x[0] - 0.3689)**2) - 10*(x[1] - 0.117)**2 - 30*(x[2] - 0.2673)**2)
        - 1.2*m.exp(-(0.1*(x[0] - 0.4699)**2) - 10*(x[1] - 0.4387)**2 - 35*(x[2] - 0.747)**2)
        - 3*m.exp(-(3*(x[0] - 0.1091)**2) - 10*(x[1] - 0.8732)**2 - 30*(x[2] - 0.5547)**2)
        - 3.2*m.exp(-(0.1*(x[0] - 0.0381)**2) - 10*(x[1] - 0.5743)**2 - 35*(x[2] - 0.8828)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
