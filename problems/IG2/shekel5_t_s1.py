"""shekel5_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: shekel5
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    -10.1531996791, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       shekel5_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(9.270074012447434, lb=4.689, ub=11.132))
    x.append(m.Var(-1.3771433116649865, lb=-3.902, ub=3.401))
    x.append(m.Var(4.108111897401568, lb=3.982, ub=10.744))
    x.append(m.Var(5.591279422146322, lb=-2.06, ub=6.445))
    m.Minimize(-(1/((x[0] - 5.92)**2 + (x[1] - 1.4249999999999998)**2 + (x[2] - 5.086)**2 + (x[3] - 4.64)**2 + 0.1))
        - 1/((x[0] - 2.92)**2 + (x[1] + 1.5750000000000002)**2 + (x[2] - 2.0860000000000003)**2
        + (x[3] - 1.6400000000000001)**2 + 0.2)
        - 1/((x[0] - 9.92)**2 + (x[1] - 5.425)**2 + (x[2] - 9.086)**2 + (x[3] - 8.64)**2 + 0.2)
        - 1/((x[0] - 7.92)**2 + (x[1] - 3.425)**2 + (x[2] - 7.086)**2 + (x[3] - 6.64)**2 + 0.4)
        - 1/((x[0] - 4.92)**2 + (x[1] - 4.425)**2 + (x[2] - 4.086)**2 + (x[3] - 7.64)**2 + 0.4))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
