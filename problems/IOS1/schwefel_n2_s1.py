"""schwefel_n2_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: schwefel
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 0 equations, 0 slacks
Model:        2 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric sqrt; nonsmooth
Reference:    3.41060513165e-13, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       schwefel_n2_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(164.21993429792224, lb=-500, ub=500))
    x.append(m.Var(434.9718316150137, lb=-500, ub=500))
    m.Minimize(837.9657745448678 - x[0]*m.sin(m.sqrt(m.abs(x[0]))) - x[1]*m.sin(m.sqrt(m.abs(x[1]))))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
