"""branin_s1

Set:          IG1, Multimodal test functions
Application:  global optimization test function: branin
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.39788735773, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       branin_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.8379689442241691, lb=-5, ub=10))
    x.append(m.Var(12.067349364058067, lb=0, ub=15))
    m.Minimize((x[1] + 1.5915494309189535*x[0] - 0.12918450914398066*x[0]**2 - 6)**2 + 9.602112642270262*m.cos(x[0]) + 10)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
