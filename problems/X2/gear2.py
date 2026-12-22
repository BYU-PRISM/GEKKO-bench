"""gear2

Set:          X2, MINLPLib
Application:  Gear Train Design
Type:         MINLP, minimize
Solver size:  28 variables (24 integer), 4 equations, 0 slacks
Model:        28 variables, 4 constraints (4 equalities), 28 linear or quadratic nonzeros
Features:     convexity not established; mixed binary; equality constraints only; functions: division
Reference:    2.700857149e-12, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       gear2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(12, lb=12, ub=60) for _ in range(4)]
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(24)]
    m.Equation(x[0] - x[4] - 2*x[5] - 4*x[6] - 8*x[7] - 16*x[8] - 32*x[9] == 0)
    m.Equation(x[1] - x[10] - 2*x[11] - 4*x[12] - 8*x[13] - 16*x[14] - 32*x[15] == 0)
    m.Equation(x[2] - x[16] - 2*x[17] - 4*x[18] - 8*x[19] - 16*x[20] - 32*x[21] == 0)
    m.Equation(x[3] - x[22] - 2*x[23] - 4*x[24] - 8*x[25] - 16*x[26] - 32*x[27] == 0)
    m.Minimize((0.14427932477276 - x[0]*x[1]/(x[2]*x[3]))**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
