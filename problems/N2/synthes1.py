"""synthes1

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  12 variables (0 integer), 6 equations, 6 slacks
Model:        6 variables, 6 constraints (0 equalities), 17 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only; nonlinear constraints; functions: log
Reference:    0.759284188869, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       synthes1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=2) for _ in range(2)]
    x += [m.Var(0, lb=0, ub=1) for _ in range(4)]
    m.Equation(0.8*x[2] - 0.8*m.log(x[1] + 1) - 0.96*m.log(x[0] - x[1] + 1) <= 0)
    m.Equation(x[2] + 2*x[5] - 1.2*m.log(x[0] - x[1] + 1) - m.log(x[1] + 1) <= 2)
    m.Equation(x[0] - x[1] >= 0)
    m.Equation(2*x[3] - x[1] >= 0)
    m.Equation(x[1] - x[0] + 2*x[4] >= 0)
    m.Equation(-x[3] - x[4] >= -1)
    m.Minimize(10*x[0] - 7*x[2] + 5*x[3] + 6*x[4] + 8*x[5] - 18*m.log(x[1] + 1) - 19.2*m.log(x[0] - x[1] + 1) + 10)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
