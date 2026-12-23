"""misc-kleemin8

Set:          L5, Meszaros LP collection
Application:  Klee-Minty cube, worst case for the simplex method
Type:         LP, minimize
Solver size:  16 variables (0 integer), 8 equations, 8 slacks
Model:        8 variables, 8 constraints (0 equalities), 44 linear or quadratic nonzeros
Features:     inequality constraints only; wide coefficient range (2e+07)
Reference:    -100000000000000.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       meszaros-misc__kleemin8.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(8)]
    m.Equation(x[0] <= 1)
    m.Equation(20*x[0] + x[1] <= 100)
    m.Equation(200*x[0] + 20*x[1] + x[2] <= 10000)
    m.Equation(2000*x[0] + 200*x[1] + 20*x[2] + x[3] <= 1000000)
    m.Equation(20000*x[0] + 2000*x[1] + 200*x[2] + 20*x[3] + x[4] <= 100000000)
    m.Equation(200000*x[0] + 20000*x[1] + 2000*x[2] + 200*x[3] + 20*x[4] + x[5] <= 10000000000)
    m.Equation(2000000*x[0] + 200000*x[1] + 20000*x[2] + 2000*x[3] + 200*x[4] + 20*x[5] + x[6] <= 1000000000000)
    m.Equation(20000000*x[0] + 2000000*x[1] + 200000*x[2] + 20000*x[3] + 2000*x[4] + 200*x[5] + 20*x[6] + x[7] <= 100000000000000)
    m.Minimize(-(10000000*x[0]) - 1000000*x[1] - 100000*x[2] - 10000*x[3] - 1000*x[4] - 100*x[5] - 10*x[6] - x[7])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
