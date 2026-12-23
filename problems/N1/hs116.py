"""hs116

Set:          N1, Hock-Schittkowski
Application:  3 stage membrane separation model
Type:         NLP, minimize
Solver size:  41 variables (0 integer), 28 equations, 15 slacks
Model:        13 variables, 28 constraints (13 equalities), 45 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; two-sided rows
Reference:    97.587448906, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       hs116.nl
Also in:      N5/hs116
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=0))
    x.append(m.Var(0.8, lb=0))
    x.append(m.Var(0.9, lb=0))
    x.append(m.Var(0.1, lb=0))
    x.append(m.Var(0.14, lb=0))
    x.append(m.Var(0.5, lb=0))
    x.append(m.Var(489, lb=0))
    x.append(m.Var(80, lb=0))
    x.append(m.Var(650, lb=0))
    x.append(m.Var(450, lb=0))
    x += [m.Var(150, lb=0) for _ in range(3)]
    m.Equation(x[12] - 1.262626*x[9] + 1.231059*(x[2]*x[9]) >= 0)
    m.Equation(x[4] - 0.03475*x[1] + 0.00975*x[1]**2 - 0.975*(x[1]*x[4]) >= 0)
    m.Equation(x[5] - 0.03475*x[2] + 0.00975*x[2]**2 - 0.975*(x[2]*x[5]) >= 0)
    m.Equation(x[3] - 0.03475*x[0] + 0.00975*x[0]**2 - 0.975*(x[0]*x[3]) >= 0)
    m.Equation(x[11] - 1.262626*x[8] + 1.231059*(x[1]*x[8]) >= 0)
    m.Equation(x[10] - 1.262626*x[7] + 1.231059*(x[0]*x[7]) >= 0)
    m.Equation(x[4]*x[6] - x[0]*x[7] - x[3]*x[6] + x[3]*x[7] >= 0)
    m.Equation(0.002*(x[0]*x[7]) - x[4] - x[5] - 0.002*(x[1]*x[8]) - 0.002*(x[4]*x[7]) + 0.002*(x[5]*x[8]) >= -1)
    m.Equation(500*x[5] - 500*x[1] + x[1]*x[8] - x[2]*x[9] - x[5]*x[8] + x[1]*x[9] >= 0)
    m.Equation(x[1] - 0.002*(x[1]*x[9]) + 0.002*(x[2]*x[9]) >= 0.9)
    m.Equation(x[2] - x[1] >= 0)
    m.Equation(x[1] - x[0] >= 0)
    m.Equation(0.002*x[7] - 0.002*x[6] >= -1)
    m.Equation(x[10] + x[11] + x[12] >= 50)
    m.Equation(x[10] + x[11] + x[12] <= 250)
    r0 = m.Var(0.1, lb=0.1, ub=1)
    m.Equation(r0 == x[0])
    r1 = m.Var(0.1, lb=0.1, ub=1)
    m.Equation(r1 == x[1])
    r2 = m.Var(0.1, lb=0.1, ub=1)
    m.Equation(r2 == x[2])
    r3 = m.Var(0.0001, lb=0.0001, ub=0.1)
    m.Equation(r3 == x[3])
    r4 = m.Var(0.1, lb=0.1, ub=0.9)
    m.Equation(r4 == x[4])
    r5 = m.Var(0.1, lb=0.1, ub=0.9)
    m.Equation(r5 == x[5])
    r6 = m.Var(0.1, lb=0.1, ub=1000)
    m.Equation(r6 == x[6])
    r7 = m.Var(0.1, lb=0.1, ub=1000)
    m.Equation(r7 == x[7])
    r8 = m.Var(500, lb=500, ub=1000)
    m.Equation(r8 == x[8])
    r9 = m.Var(0.1, lb=0.1, ub=500)
    m.Equation(r9 == x[9])
    r10 = m.Var(1, lb=1, ub=150)
    m.Equation(r10 == x[10])
    r11 = m.Var(0.0001, lb=0.0001, ub=150)
    m.Equation(r11 == x[11])
    r12 = m.Var(0.0001, lb=0.0001, ub=150)
    m.Equation(r12 == x[12])
    m.Minimize(x[10] + x[11] + x[12])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
