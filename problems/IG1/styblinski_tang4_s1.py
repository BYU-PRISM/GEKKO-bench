"""styblinski_tang4_s1

Set:          IG1, Multimodal test functions
Application:  global optimization test function: styblinski tang4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    -156.664662815, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       styblinski_tang4_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.2849982276058496, lb=-5, ub=5))
    x.append(m.Var(-3.6303555490222084, lb=-5, ub=5))
    x.append(m.Var(4.0379583147070495, lb=-5, ub=5))
    x.append(m.Var(-2.388755242692696, lb=-5, ub=5))
    m.Minimize(2.5*x[0] + 2.5*x[1] + 2.5*x[2] + 2.5*x[3]
        + 0.5*(x[0]**4 - 16*x[0]**2 + x[1]**4 - 16*x[1]**2 + x[2]**4 - 16*x[2]**2 + x[3]**4 - 16*x[3]**2))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
