"""hartmann3_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: hartmann3
Type:         NLP, minimize
Solver size:  3 variables (0 integer), 0 equations, 0 slacks
Model:        3 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: exp
Reference:    -3.86277979, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       hartmann3_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.25395140711620434, lb=0.174, ub=0.968))
    x.append(m.Var(1.1190794593971212, lb=0.647, ub=1.342))
    x.append(m.Var(1.3871323505320483, lb=0.819, ub=1.562))
    m.Minimize(-m.exp(-(3*(x[0] - 0.5639000000000001)**2) - 10*(x[1] - 0.319)**2 - 30*(x[2] - 0.3833)**2)
        - 1.2*m.exp(-(0.1*(x[0] - 0.6649)**2) - 10*(x[1] - 0.6407)**2 - 35*(x[2] - 0.863)**2)
        - 3*m.exp(-(3*(x[0] - 0.30410000000000004)**2) - 10*(x[1] - 1.0752)**2 - 30*(x[2] - 0.6707)**2)
        - 3.2*m.exp(-(0.1*(x[0] - 0.2331)**2) - 10*(x[1] - 0.7763)**2 - 35*(x[2] - 0.9988)**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
