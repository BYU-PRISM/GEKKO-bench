"""lotschd

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple quadratic program inspired by the economic lot scheduling problem
Type:         QP, minimize
Solver size:  12 variables (0 integer), 7 equations, 0 slacks
Model:        12 variables, 7 constraints (7 equalities), 54 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    2398.41583664, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       lotschd.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(12)]
    m.Equation(1.8*x[0] - x[6] == 11)
    m.Equation(2.2*x[1] - x[2] - 2*x[7] - x[8] == 3)
    m.Equation(5.1*x[2] - x[0] - x[1] - x[3] - x[4] - x[5] - x[6] - x[7] - 2*x[8] - x[9] - x[10] - x[11] == 20)
    m.Equation(2.2*x[3] - x[0] - x[4] - x[5] - x[6] - 2*x[9] - x[10] - x[11] == 17)
    m.Equation(1.8*x[4] - x[0] - x[6] - x[10] == 9)
    m.Equation(7.4*x[5] - x[0] - x[1] - x[2] - x[3] - x[4] - x[6] - x[7] - x[8] - x[9] - x[10] - x[11] == 20)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7] + x[8] + x[9] + x[10] + x[11] == 126.1)
    m.Minimize((1.502*x[0])**2 + (1.126*x[1])**2 + (0.815*x[2])**2 + (1.268*x[3])**2 + (1.502*x[4])**2
        + (0.74*x[5])**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
