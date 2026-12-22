"""hs118

Set:          N1, Hock-Schittkowski
Application:  nonlinear programming test problem, no. 118 in Hock-Schittkowski
Type:         QP, minimize
Solver size:  32 variables (0 integer), 17 equations, 5 slacks
Model:        15 variables, 17 constraints (12 equalities), 54 linear or quadratic nonzeros
Features:     convex; two-sided rows
Reference:    664.820442969, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs118.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(20, lb=8, ub=21))
    x.append(m.Var(55, lb=43, ub=57))
    x.append(m.Var(15, lb=3, ub=16))
    x.append(m.Var(20, lb=0, ub=90))
    x.append(m.Var(60, lb=0, ub=120))
    x.append(m.Var(20, lb=0, ub=60))
    x.append(m.Var(20, lb=0, ub=90))
    x.append(m.Var(60, lb=0, ub=120))
    x.append(m.Var(20, lb=0, ub=60))
    x.append(m.Var(20, lb=0, ub=90))
    x.append(m.Var(60, lb=0, ub=120))
    x.append(m.Var(20, lb=0, ub=60))
    x.append(m.Var(20, lb=0, ub=90))
    x.append(m.Var(60, lb=0, ub=120))
    x.append(m.Var(20, lb=0, ub=60))
    r0 = m.Var(0, lb=-7, ub=6)
    m.Equation(r0 == x[3] - x[0])
    r1 = m.Var(0, lb=-7, ub=6)
    m.Equation(r1 == x[6] - x[3])
    r2 = m.Var(0, lb=-7, ub=6)
    m.Equation(r2 == x[9] - x[6])
    r3 = m.Var(0, lb=-7, ub=6)
    m.Equation(r3 == x[12] - x[9])
    r4 = m.Var(0, lb=-7, ub=7)
    m.Equation(r4 == x[4] - x[1])
    r5 = m.Var(0, lb=-7, ub=7)
    m.Equation(r5 == x[7] - x[4])
    r6 = m.Var(0, lb=-7, ub=7)
    m.Equation(r6 == x[10] - x[7])
    r7 = m.Var(0, lb=-7, ub=7)
    m.Equation(r7 == x[13] - x[10])
    r8 = m.Var(0, lb=-7, ub=6)
    m.Equation(r8 == x[5] - x[2])
    r9 = m.Var(0, lb=-7, ub=6)
    m.Equation(r9 == x[8] - x[5])
    r10 = m.Var(0, lb=-7, ub=6)
    m.Equation(r10 == x[11] - x[8])
    r11 = m.Var(0, lb=-7, ub=6)
    m.Equation(r11 == x[14] - x[11])
    m.Equation(x[0] + x[1] + x[2] >= 60)
    m.Equation(x[3] + x[4] + x[5] >= 50)
    m.Equation(x[6] + x[7] + x[8] >= 70)
    m.Equation(x[9] + x[10] + x[11] >= 85)
    m.Equation(x[12] + x[13] + x[14] >= 100)
    m.Minimize(2.3*x[0] + 1.7*x[1] + 2.2*x[2] + 2.3*x[3] + 1.7*x[4] + 2.2*x[5] + 2.3*x[6] + 1.7*x[7] + 2.2*x[8]
        + 2.3*x[9] + 1.7*x[10] + 2.2*x[11] + 2.3*x[12] + 1.7*x[13] + 2.2*x[14] + 0.0001*x[0]**2
        + 0.0001*x[1]**2 + 0.00015*x[2]**2 + 0.0001*x[3]**2 + 0.0001*x[4]**2 + 0.00015*x[5]**2
        + 0.0001*x[6]**2 + 0.0001*x[7]**2 + 0.00015*x[8]**2 + 0.0001*x[9]**2 + 0.0001*x[10]**2
        + 0.00015*x[11]**2 + 0.0001*x[12]**2 + 0.0001*x[13]**2 + 0.00015*x[14]**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
