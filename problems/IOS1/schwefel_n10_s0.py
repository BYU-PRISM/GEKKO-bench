"""schwefel_n10_s0

Set:          IOS1, Oscillatory test functions
Application:  oscillatory test function: schwefel
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 0 equations, 0 slacks
Model:        10 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: trigonometric sqrt; nonsmooth
Reference:    1.81898940355e-12, optimal (known global value)
Checked:      model equals the source; feasible, worse than the reference
Source:       schwefel_n10_s0.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-494.6961320432122, lb=-500, ub=500))
    x.append(m.Var(-59.68834928651978, lb=-500, ub=500))
    x.append(m.Var(154.22142093720277, lb=-500, ub=500))
    x.append(m.Var(394.1270899543133, lb=-500, ub=500))
    x.append(m.Var(436.8684860722932, lb=-500, ub=500))
    x.append(m.Var(-213.15278527792958, lb=-500, ub=500))
    x.append(m.Var(-347.61888033371423, lb=-500, ub=500))
    x.append(m.Var(295.57647845025656, lb=-500, ub=500))
    x.append(m.Var(308.72576951692326, lb=-500, ub=500))
    x.append(m.Var(-480.2825115121349, lb=-500, ub=500))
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
