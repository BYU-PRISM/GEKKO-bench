"""three_hump_camel_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: three hump camel
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       three_hump_camel_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(3.203290837033169, lb=-5, ub=5))
    x.append(m.Var(-2.649923652934806, lb=-5, ub=5))
    m.Minimize(2*x[0]**2 - 1.05*x[0]**4 + 0.16666666666666666*x[0]**6 + x[0]*x[1] + x[1]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
