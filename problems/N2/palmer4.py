"""palmer4

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  nonlinear least squares problem with bounds arising from chemical kinetics. model: H-N=C=Se TZVP
              + MP2 fitting Y to A X**2 + B / ( C + X**2 / D ), B, C, D nonnegative
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 0 equations, 0 slacks
Model:        4 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; bounds only; functions: division
Reference:    2285.38322545, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       palmer4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(1))
    x += [m.Var(1, lb=0) for _ in range(3)]
    m.Minimize((67.27625 - 2.749172911969*x[0] - x[1]/(x[2] + 2.749172911969/x[3]))**2
        + (52.8537 - 2.4674000736160004*x[0] - x[1]/(x[2] + 2.4674000736160004/x[3]))**2
        + (30.2718 - 1.949550365169*x[0] - x[1]/(x[2] + 1.949550365169/x[3]))**2
        + (14.9888 - 1.4926241929*x[0] - x[1]/(x[2] + 1.4926241929/x[3]))**2
        + (5.5675 - 1.0966236512040002*x[0] - x[1]/(x[2] + 1.0966236512040002/x[3]))**2
        + (0.92603 - 0.7615442022250001*x[0] - x[1]/(x[2] + 0.7615442022250001/x[3]))**2
        + (-(0.549257372161*x[0]) - x[1]/(x[2] + 0.549257372161/x[3]))**2
        + (0.085108 - 0.487388289424*x[0] - x[1]/(x[2] + 0.487388289424/x[3]))**2
        + (1.867422 - 0.27415591280100005*x[0] - x[1]/(x[2] + 0.27415591280100005/x[3]))**2
        + (5.014768 - 0.121847072356*x[0] - x[1]/(x[2] + 0.121847072356/x[3]))**2
        + (8.26352 - 0.030461768089*x[0] - x[1]/(x[2] + 0.030461768089/x[3]))**2
        + (9.8046208 - x[1]/x[2])**2
        + (8.26352 - 0.030461768089*x[0] - x[1]/(x[2] + 0.030461768089/x[3]))**2
        + (5.014768 - 0.121847072356*x[0] - x[1]/(x[2] + 0.121847072356/x[3]))**2
        + (1.867422 - 0.27415591280100005*x[0] - x[1]/(x[2] + 0.27415591280100005/x[3]))**2
        + (0.085108 - 0.487388289424*x[0] - x[1]/(x[2] + 0.487388289424/x[3]))**2
        + (-(0.549257372161*x[0]) - x[1]/(x[2] + 0.549257372161/x[3]))**2
        + (0.92603 - 0.7615442022250001*x[0] - x[1]/(x[2] + 0.7615442022250001/x[3]))**2
        + (5.5675 - 1.0966236512040002*x[0] - x[1]/(x[2] + 1.0966236512040002/x[3]))**2
        + (14.9888 - 1.4926241929*x[0] - x[1]/(x[2] + 1.4926241929/x[3]))**2
        + (30.2718 - 1.949550365169*x[0] - x[1]/(x[2] + 1.949550365169/x[3]))**2
        + (52.8537 - 2.4674000736160004*x[0] - x[1]/(x[2] + 2.4674000736160004/x[3]))**2
        + (67.27625 - 2.749172911969*x[0] - x[1]/(x[2] + 2.749172911969/x[3]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
