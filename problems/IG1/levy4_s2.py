"""levy4_s2

Set:          IG1, Multimodal test functions
Application:  global optimization test function: levy4
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric
Reference:    0.0, optimal (documented global minimum)
Checked:      model equals the source; feasible, worse than the reference
Source:       levy4_s2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(7.410358266340676, lb=-10, ub=10))
    x.append(m.Var(0.3560645869612493, lb=-10, ub=10))
    x.append(m.Var(-2.061494666712531, lb=-10, ub=10))
    x.append(m.Var(2.7069556449002246, lb=-10, ub=10))
    m.Minimize(m.sin(3.141592653589793*(0.25*x[0] + 0.75))**2
        + (0.25*x[3] - 0.25)**2*(m.sin(6.283185307179586*(0.25*x[3] + 0.75))**2 + 1)
        + (0.25*x[0] - 0.25)**2*(10*m.sin(0.7853981633974483*x[0] + 3.356194490192345)**2 + 1)
        + (0.25*x[1] - 0.25)**2*(10*m.sin(0.7853981633974483*x[1] + 3.356194490192345)**2 + 1)
        + (0.25*x[2] - 0.25)**2*(10*m.sin(0.7853981633974483*x[2] + 3.356194490192345)**2 + 1))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
