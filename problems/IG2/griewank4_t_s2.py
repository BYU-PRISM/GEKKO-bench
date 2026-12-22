"""griewank4_t_s2

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: griewank4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       griewank4_t_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-2.6450532137300726, lb=-47.305, ub=18.296))
    x.append(m.Var(50.55222656184404, lb=-2.04, ub=76.149))
    x.append(m.Var(31.680961273619133, lb=-24.713, ub=43.986))
    x.append(m.Var(11.480668742526092, lb=9.086, ub=77.474))
    m.Minimize(0.00025*((x[0] + 0.657)**2 + (x[1] - 6.293)**2 + (x[2] + 7.302)**2 + (x[3] - 24.643)**2)
        - m.cos(x[0] + 0.657)*m.cos(0.7071067811865475*(x[1] - 6.293))*m.cos(0.5773502691896258*(x[2] + 7.302))*m.cos(0.5*(x[3] - 24.643)) + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
