"""shekel10_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: shekel10
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    -10.5364098167, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       shekel10_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.15867579009161048, lb=-5.681, ub=2.469))
    x.append(m.Var(1.6917058416974036, lb=1.009, ub=7.161))
    x.append(m.Var(2.622683056532892, lb=0.189, ub=7.57))
    x.append(m.Var(8.155152574440155, lb=1.798, ub=8.677))
    m.Minimize(-(1/((x[0] - 1.1640000000000001)**2 + (x[1] - 1.9060000000000001)**2 + (x[2] - 5.998)**2 + (x[3] - 6.692)**2 + 0.1))
        - 1/((x[0] + 1.8359999999999999)**2 + (x[1] + 1.0939999999999999)**2 + (x[2] - 2.998)**2 + (x[3] - 3.692)**2 + 0.2)
        - 1/((x[0] - 5.164)**2 + (x[1] - 5.906000000000001)**2 + (x[2] - 9.998)**2 + (x[3] - 10.692)**2 + 0.2)
        - 1/((x[0] - 3.164)**2 + (x[1] - 3.906)**2 + (x[2] - 7.998)**2 + (x[3] - 8.692)**2 + 0.4)
        - 1/((x[0] - 0.16400000000000015)**2 + (x[1] - 4.906000000000001)**2 + (x[2] - 4.998)**2 + (x[3] - 9.692)**2 + 0.4)
        - 1/((x[0] + 0.8359999999999999)**2 + (x[1] - 6.906000000000001)**2 + (x[2] - 3.998)**2 + (x[3] - 11.692)**2 + 0.6)
        - 1/((x[0] - 2.164)**2 + (x[1] - 2.906)**2 + (x[2] - 4.998)**2 + (x[3] - 5.692)**2 + 0.3)
        - 1/((x[0] - 5.164)**2 + (x[1] + 1.0939999999999999)**2 + (x[2] - 9.998)**2 + (x[3] - 3.692)**2 + 0.7)
        - 1/((x[0] - 3.164)**2 + (x[1] + 0.09399999999999986)**2 + (x[2] - 7.998)**2 + (x[3] - 4.692)**2 + 0.5)
        - 1/((x[0] - 4.164)**2 + (x[1] - 1.5060000000000002)**2 + (x[2] - 8.998)**2 + (x[3] - 6.292)**2 + 0.5))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
