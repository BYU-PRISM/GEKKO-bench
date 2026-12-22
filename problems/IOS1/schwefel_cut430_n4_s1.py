"""schwefel_cut430_n4_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: schwefel
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric sqrt; nonsmooth
Reference:    6.8212102633e-13, optimal (known global value)
Checked:      model equals the source; same answer
Source:       schwefel_cut430_n4_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-374.0847194290344, lb=-500, ub=430))
    x.append(m.Var(329.89455817292765, lb=-500, ub=430))
    x.append(m.Var(-60.579049516098905, lb=-500, ub=430))
    x.append(m.Var(197.43151386867055, lb=-500, ub=430))
    m.Minimize(1675.9315490897357 - x[0]*m.sin(m.sqrt(m.abs(x[0]))) - x[1]*m.sin(m.sqrt(m.abs(x[1])))
        - x[2]*m.sin(m.sqrt(m.abs(x[2]))) - x[3]*m.sin(m.sqrt(m.abs(x[3]))))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
