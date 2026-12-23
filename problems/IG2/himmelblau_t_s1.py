"""himmelblau_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: himmelblau
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       himmelblau_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-7.4649540251607185, lb=-9.256, ub=-2.285))
    x.append(m.Var(-0.951190987884952, lb=-6.118, ub=0.803))
    m.Minimize((x[1] + (x[0] + 0.264)**2 - 9.7)**2 + (x[0] + (x[1] + 1.3)**2 - 6.736)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
