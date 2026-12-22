"""misc-farm

Set:          L5, Meszaros LP collection
Application:  application not documented by the source
Type:         LP, minimize
Solver size:  17 variables (0 integer), 7 equations, 5 slacks
Model:        12 variables, 7 constraints (2 equalities), 48 linear or quadratic nonzeros
Reference:    17500.0, optimal (HiGHS on the source file)
Checked:      model equals the source; same answer
Source:       meszaros-misc__farm.mps
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0, lb=0) for _ in range(12)]
    m.Equation(4*x[0] + 4*x[1] + 2*x[2] + 2*x[3] + x[4] + x[5] + 250*x[6] + 250*x[7] + 125*x[8] + 125*x[9] <= 25000)
    m.Equation(x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + 2*x[6] + 2*x[7] + x[8] + x[9] <= 300)
    m.Equation(20*x[0] + 15*x[1] + 30*x[6] + 20*x[8] + x[10] <= 1500)
    m.Equation(40*x[1] + 35*x[3] + 50*x[5] + 15*x[7] + 10*x[9] + x[11] == 5000)
    m.Equation(x[4] == 0)
    m.Equation(x[6] + x[7] <= 50)
    m.Equation(x[8] + x[9] <= 100)
    m.Minimize(346*x[0] + 346*x[1] + 248*x[2] + 248*x[3] + 399*x[4] + 399*x[5] + 200*x[6] + 200*x[7] + 75*x[8]
        + 75*x[9] + 2.35*x[10] + 3.5*x[11])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
