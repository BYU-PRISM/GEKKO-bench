"""griewank_ring_n4_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: griewank
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 1 equation, 0 slacks
Model:        4 variables, 1 constraint (1 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; functions:
              trigonometric; two-sided rows
Reference:    0.0, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       griewank_ring_n4_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-510.3900248031083, lb=-600, ub=600))
    x.append(m.Var(455.73102945212395, lb=-600, ub=600))
    x.append(m.Var(-514.0766510255842, lb=-600, ub=600))
    x.append(m.Var(-540.4209772660736, lb=-600, ub=600))
    r0 = m.Var(900, lb=900, ub=6400)
    m.Equation(r0 == (x[0] - 167)**2 + (x[1] + 231)**2 + (x[2] - 83)**2 + (x[3] - 317)**2)
    m.Minimize(0.00025*((x[0] - 137)**2 + (x[1] + 211)**2 + (x[2] - 58)**2 + (x[3] - 302)**2)
        - m.cos(x[0] - 137)*m.cos(0.7071067811865475*(x[1] + 211))*m.cos(0.5773502691896258*(x[2] - 58))*m.cos(0.5*(x[3] - 302)) + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
