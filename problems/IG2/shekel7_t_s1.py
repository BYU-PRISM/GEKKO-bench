"""shekel7_t_s1

Set:          IG2, Multimodal test functions, shifted boxes
Application:  global optimization test function: shekel7
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    -10.4029405668, optimal (documented global minimum)
Checked:      model equals the source; same answer
Source:       shekel7_t_s1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.9339899512663044, lb=-4.361, ub=3.886))
    x.append(m.Var(3.206202224066114, lb=2.692, ub=9.482))
    x.append(m.Var(0.34729755178868205, lb=-2.603, ub=3.468))
    x.append(m.Var(-0.3032181186245252, lb=-0.674, ub=7.391))
    m.Minimize(-(1/((x[0] - 2.4370000000000003)**2 + (x[1] - 4.092)**2 + (x[2] - 2.114)**2 + (x[3] - 5.614)**2 + 0.1))
        - 1/((x[0] + 0.563)**2 + (x[1] - 1.092)**2 + (x[2] + 0.8859999999999999)**2 + (x[3] - 2.614)**2 + 0.2)
        - 1/((x[0] - 6.437)**2 + (x[1] - 8.092)**2 + (x[2] - 6.114)**2 + (x[3] - 9.614)**2 + 0.2)
        - 1/((x[0] - 4.437)**2 + (x[1] - 6.092)**2 + (x[2] - 4.114)**2 + (x[3] - 7.614)**2 + 0.4)
        - 1/((x[0] - 1.437)**2 + (x[1] - 7.092)**2 + (x[2] - 1.114)**2 + (x[3] - 8.614)**2 + 0.4)
        - 1/((x[0] - 0.43700000000000006)**2 + (x[1] - 9.092)**2 + (x[2] - 0.1140000000000001)**2
        + (x[3] - 10.614)**2 + 0.6)
        - 1/((x[0] - 3.4370000000000003)**2 + (x[1] - 5.092)**2 + (x[2] - 1.114)**2 + (x[3] - 4.614)**2 + 0.3))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
