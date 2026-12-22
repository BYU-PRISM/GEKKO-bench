"""hong

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 1 equation, 0 slacks
Model:        4 variables, 1 constraint (1 equalities), 4 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: exp
Reference:    1.34730658351, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hong.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5, lb=0, ub=1) for _ in range(4)]
    m.Equation(x[0] + x[1] + x[2] + x[3] == 1)
    m.Minimize(0.08*m.exp(9.5*x[0]) + 3.95*m.exp(5.5*x[1]) + 1657834*m.exp(-(1.48*(4*x[2] + 9))) + 0.89*m.exp(7*x[3]) - 3.5800000000000005)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
