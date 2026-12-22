"""griewank4_s1

Set:          IG1, Multimodal test functions
Application:  global optimization test function: griewank4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       griewank4_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(28.596597886266977, lb=-50, ub=50))
    x.append(m.Var(-17.67635189119123, lb=-50, ub=50))
    x.append(m.Var(33.693383049762204, lb=-50, ub=50))
    x.append(m.Var(-28.279158891278044, lb=-50, ub=50))
    m.Minimize(0.00025*(x[0]**2 + x[1]**2 + x[2]**2 + x[3]**2)
        - m.cos(x[0])*m.cos(0.7071067811865475*x[1])*m.cos(0.5773502691896258*x[2])*m.cos(0.5*x[3]) + 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
