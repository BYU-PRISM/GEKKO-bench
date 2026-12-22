"""schwefel_n10_s1

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: schwefel
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric sqrt; nonsmooth
Reference:    1.81898940355e-12, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       schwefel_n10_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(58.11888864298942, lb=-500, ub=500))
    x.append(m.Var(-222.77907532340015, lb=-500, ub=500))
    x.append(m.Var(-330.90763066053194, lb=-500, ub=500))
    x.append(m.Var(-437.8199481586005, lb=-500, ub=500))
    x.append(m.Var(306.1672469750604, lb=-500, ub=500))
    x.append(m.Var(320.38518687481337, lb=-500, ub=500))
    x.append(m.Var(356.3310282611268, lb=-500, ub=500))
    x.append(m.Var(-44.71134119225076, lb=-500, ub=500))
    x.append(m.Var(-204.03477312062523, lb=-500, ub=500))
    x.append(m.Var(-311.1835321128684, lb=-500, ub=500))
    m.Minimize(4189.828872724339 - x[0]*m.sin(m.sqrt(m.abs(x[0]))) - x[1]*m.sin(m.sqrt(m.abs(x[1])))
        - x[2]*m.sin(m.sqrt(m.abs(x[2]))) - x[3]*m.sin(m.sqrt(m.abs(x[3])))
        - x[4]*m.sin(m.sqrt(m.abs(x[4]))) - x[5]*m.sin(m.sqrt(m.abs(x[5])))
        - x[6]*m.sin(m.sqrt(m.abs(x[6]))) - x[7]*m.sin(m.sqrt(m.abs(x[7])))
        - x[8]*m.sin(m.sqrt(m.abs(x[8]))) - x[9]*m.sin(m.sqrt(m.abs(x[9]))))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
