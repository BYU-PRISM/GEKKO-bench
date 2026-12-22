"""levy4_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: levy4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       levy4_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(6.917895773470802, lb=-6.257, ub=7.977))
    x.append(m.Var(0.41453283480441616, lb=-4.542, ub=11.344))
    x.append(m.Var(1.0195885509926024, lb=-5.967, ub=7.968))
    x.append(m.Var(-3.8472344811369763, lb=-5.347, ub=6.33))
    m.Minimize(m.sin(3.141592653589793*(0.25*x[0] + 1.696))**2
        + (0.25*x[3] - 1.1320000000000001)**2*(m.sin(6.283185307179586*(0.25*x[3] - 0.13200000000000012))**2 + 1)
        + (0.25*x[0] + 0.696)**2*(10*m.sin(0.7853981633974483*x[0] + 6.328141140488289)**2 + 1)
        + (0.25*x[1] + 0.16999999999999993)**2*(10*m.sin(0.7853981633974483*x[1] + 4.675663404700058)**2 + 1)
        + (0.25*x[2] + 1.0157499999999997)**2*(10*m.sin(0.7853981633974483*x[2] + 7.332665391473625)**2 + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
