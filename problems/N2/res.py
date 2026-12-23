"""res

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Dassault France ressort (spring) problem
Type:         LP, minimize
Solver size:  20 variables (0 integer), 14 equations, 2 slacks
Model:        18 variables, 14 constraints (12 equalities), 28 linear or quadratic nonzeros
Features:     no objective (feasibility)
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       res.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.15, lb=0, ub=100))
    x.append(m.Var(24.079, lb=0, ub=100))
    x.append(m.Var(9.2459e-15, lb=0, ub=30))
    x.append(m.Var(0, lb=0, ub=100))
    x.append(m.Var(0, lb=0, ub=50))
    x.append(m.Var(0.15, lb=0, ub=50))
    x.append(m.Var(6.812, lb=0, ub=30))
    x.append(m.Var(6.612, lb=0, ub=30))
    x += [m.Var(0, lb=0, ub=800) for _ in range(2)]
    x.append(m.Var(22.079, lb=0.5, ub=50))
    x.append(m.Var(0.1, lb=0.1, ub=10))
    x.append(m.Var(0.65268, lb=0, ub=20))
    x.append(m.Var(0.55268, lb=0, ub=10))
    x.append(m.Var(6.712, lb=0.1, ub=30))
    x.append(m.Var(0.15, lb=0, ub=50))
    x += [m.Var(100, lb=100, ub=1000) for _ in range(2)]
    m.Equation(-x[2] == 0)
    m.Equation(-x[3] == 0)
    m.Equation(x[6] - x[11] - x[14] == 0)
    m.Equation(x[7] + x[11] - x[14] == 0)
    m.Equation(x[11] - x[12] + x[13] == 0)
    m.Equation(x[10] - x[1] == -2)
    m.Equation(1.5*x[11] - x[0] == 0)
    m.Equation(x[5] - x[4] - x[15] == 0)
    m.Equation(x[4] == 0)
    m.Equation(x[2] - x[0] + x[5] == 0)
    m.Equation(x[8] == 0)
    m.Equation(x[9] == 0)
    m.Equation(x[8] - x[16] <= 0)
    m.Equation(x[9] - x[17] <= 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
