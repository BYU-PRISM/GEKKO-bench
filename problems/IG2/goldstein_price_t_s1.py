"""goldstein_price_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: goldstein price
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only
Reference:    3.0, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       goldstein_price_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-1.6931051445067955, lb=-1.99, ub=0.965))
    x.append(m.Var(-2.0044158556704845, lb=-3.341, ub=-0.147))
    m.Minimize(((x[0] + x[1] + 0.56)**2*(3*(x[0] - 0.268)**2 - 14*x[0] - 14*x[1] + 6*((x[0] - 0.268)*(x[1] - 0.172)) + 3*(x[1] - 0.172)**2 + 25.16) + 1)*((2*x[0] - 3*x[1] - 0.020000000000000018)**2*(48*x[1] - 32*x[0] + 12*(x[0] - 0.268)**2 - 36*((x[0] - 0.268)*(x[1] - 0.172)) + 27*(x[1] - 0.172)**2 + 18.32) + 30))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
