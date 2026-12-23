"""fccu

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple data reconciliation for a fluid catalytic cracker
Type:         QP, minimize
Solver size:  19 variables (0 integer), 8 equations, 0 slacks
Model:        19 variables, 8 constraints (8 equalities), 28 linear or quadratic nonzeros
Features:     convex; equality constraints only
Reference:    11.1491082463, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       fccu.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(1) for _ in range(19)]
    m.Equation(x[0] - x[1] + x[8] == 0)
    m.Equation(x[1] - x[2] - x[3] - x[4] - x[5] - x[6] == 0)
    m.Equation(x[6] - x[7] - x[8] == 0)
    m.Equation(x[2] - x[9] - x[10] + x[13] == 0)
    m.Equation(x[10] - x[11] - x[12] == 0)
    m.Equation(x[12] - x[13] - x[16] == 0)
    m.Equation(x[11] - x[14] - x[15] == 0)
    m.Equation(x[16] - x[17] - x[18] == 0)
    m.Minimize(5*(x[0] - 31)**2 + (x[1] - 36)**2 + (x[2] - 20)**2 + 3.0000000300000003*(x[3] - 3)**2
        + 3.0000000300000003*(x[4] - 5)**2 + 3.0000000300000003*(x[5] - 3.5)**2 + (x[6] - 4.2)**2
        + (x[7] - 0.9)**2 + (x[8] - 3.9)**2 + (x[9] - 2.2)**2 + (x[10] - 22.8)**2 + (x[11] - 6.8)**2
        + (x[12] - 19)**2 + (x[13] - 8.5)**2 + 3.0000000300000003*(x[14] - 2.2)**2
        + 3.0000000300000003*(x[15] - 2.5)**2 + (x[16] - 10.8)**2 + 3.0000000300000003*(x[17] - 6.5)**2
        + 3.0000000300000003*(x[18] - 6.5)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
