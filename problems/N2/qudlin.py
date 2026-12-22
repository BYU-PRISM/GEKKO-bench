"""qudlin

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  simple problem
Type:         QP, minimize
Solver size:  12 variables (0 integer), 0 equations, 0 slacks
Model:        12 variables, 0 constraints (0 equalities), 12 linear or quadratic nonzeros
Features:     nonconvex; bounds only
Reference:    -7200.00001801, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       qudlin.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0, ub=10) for _ in range(12)]
    m.Minimize(x[0]*x[1] - 10*x[0] - 20*x[1] - 30*x[2] - 40*x[3] - 50*x[4] - 60*x[5] - 70*x[6] - 80*x[7] - 90*x[8]
        - 100*x[9] - 110*x[10] - 120*x[11] + x[1]*x[2] + x[2]*x[3] + x[3]*x[4] + x[4]*x[5] + x[5]*x[6])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
