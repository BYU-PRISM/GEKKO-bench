"""styblinski_tang4_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: styblinski tang4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    -156.664662815, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       styblinski_tang4_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.4950873419045907, lb=-7.238, ub=1.058))
    x.append(m.Var(-2.224120702482357, lb=-6.069, ub=1.345))
    x.append(m.Var(-4.4096868334496415, lb=-10.458, ub=-3.474))
    x.append(m.Var(1.598083579494292, lb=-3.977, ub=4.075))
    m.Minimize(2.5*x[0] + 2.5*x[1] + 2.5*x[2] + 2.5*x[3]
        + 0.5*((x[0] + 2.544)**4 - 16*(x[0] + 2.544)**2 + (x[1] + 2.215)**4 - 16*(x[1] + 2.215)**2 + (x[2] + 2.367)**4
        - 16*(x[2] + 2.367)**2 + (x[3] - 0.227)**4 - 16*(x[3] - 0.227)**2) + 17.247500000000002)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
