"""ex8_4_1

Set:          X2, MINLPLib
Application:  parameter estimation in implicit models
Type:         NLP, minimize
Solver size:  22 variables (0 integer), 10 equations, 0 slacks
Model:        22 variables, 10 constraints (10 equalities), 20 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; quadratic constraints
Reference:    0.6185727593, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       ex8_4_1.nl
Also in:      N5/ex8_4_1
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(-0.328252868, lb=-0.5, ub=0.5))
    x.append(m.Var(0.950375356, lb=0.4, ub=1.4))
    x.append(m.Var(1.592212117, lb=1.3, ub=2.3))
    x.append(m.Var(2.449830504, lb=2.1, ub=3.1))
    x.append(m.Var(2.867113723, lb=2.8, ub=3.8))
    x.append(m.Var(4.898117627, lb=3.9, ub=4.9))
    x.append(m.Var(5.691133039, lb=4.7, ub=5.7))
    x.append(m.Var(5.730692483, lb=5.6, ub=6.6))
    x.append(m.Var(6.159517864, lb=6, ub=7))
    x.append(m.Var(7.568928609, lb=6.9, ub=7.9))
    x.append(m.Var(-0.594234528, lb=-2, ub=2))
    x.append(m.Var(6.243266708, lb=5.4, ub=6.4))
    x.append(m.Var(5.201137904, lb=4.9, ub=5.9))
    x.append(m.Var(4.124052867, lb=3.9, ub=4.9))
    x.append(m.Var(4.956270347, lb=4.1, ub=5.1))
    x.append(m.Var(3.500210669, lb=3, ub=4))
    x.append(m.Var(3.778733378, lb=3.2, ub=4.2))
    x.append(m.Var(3.062250467, lb=2.3, ub=3.3))
    x.append(m.Var(2.939718759, lb=2.3, ub=3.3))
    x.append(m.Var(2.150080533, lb=1.9, ub=2.9))
    x.append(m.Var(1.435356381, lb=1, ub=2))
    x.append(m.Var(3.59700266, lb=0, ub=10))
    m.Equation(x[21] - x[11] + x[10]*x[0] == 0)
    m.Equation(x[21] - x[12] + x[10]*x[1] == 0)
    m.Equation(x[21] - x[13] + x[10]*x[2] == 0)
    m.Equation(x[21] - x[14] + x[10]*x[3] == 0)
    m.Equation(x[21] - x[15] + x[10]*x[4] == 0)
    m.Equation(x[21] - x[16] + x[10]*x[5] == 0)
    m.Equation(x[21] - x[17] + x[10]*x[6] == 0)
    m.Equation(x[21] - x[18] + x[10]*x[7] == 0)
    m.Equation(x[21] - x[19] + x[10]*x[8] == 0)
    m.Equation(x[21] - x[20] + x[10]*x[9] == 0)
    m.Minimize(x[0]**2 + (x[11] - 5.9)**2 + (x[1] - 0.9)**2 + (x[12] - 5.4)**2 + (x[2] - 1.8)**2 + (x[13] - 4.4)**2
        + (x[3] - 2.6)**2 + (x[14] - 4.6)**2 + (x[4] - 3.3)**2 + (x[15] - 3.5)**2 + (x[5] - 4.4)**2
        + (x[16] - 3.7)**2 + (x[6] - 5.2)**2 + (x[17] - 2.8)**2 + (x[7] - 6.1)**2 + (x[18] - 2.8)**2
        + (x[8] - 6.5)**2 + (x[19] - 2.4)**2 + (x[9] - 7.4)**2 + (x[20] - 1.5)**2)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
