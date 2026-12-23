"""sep1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  38 variables (2 integer), 31 equations, 9 slacks
Model:        29 variables, 31 constraints (22 equalities), 86 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; quadratic constraints
Reference:    -510.0809844, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       sep1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=50) for _ in range(2)]
    x += [m.Var(0.1, lb=0, ub=1) for _ in range(3)]
    x.append(m.Var(10, lb=0, ub=50))
    x.append(m.Var(2.5, lb=0, ub=50))
    x.append(m.Var(4, lb=0, ub=50))
    x.append(m.Var(14, lb=0, ub=50))
    x.append(m.Var(8, lb=0, ub=25))
    x.append(m.Var(25, lb=0, ub=25))
    x += [m.Var(0, lb=0, ub=50) for _ in range(16)]
    x += [m.Var(0.5, lb=0, ub=1, integer=integer) for _ in range(2)]
    m.Equation(x[11] - x[2]*x[0] == 0)
    m.Equation(x[12] - x[2]*x[1] == 0)
    m.Equation(x[13] - x[3]*x[0] == 0)
    m.Equation(x[14] - x[3]*x[1] == 0)
    m.Equation(x[15] - x[4]*x[0] == 0)
    m.Equation(x[16] - x[4]*x[1] == 0)
    m.Equation(x[0] - 0.55*x[9] - 0.5*x[10] == 0)
    m.Equation(x[1] - 0.45*x[9] - 0.5*x[10] == 0)
    m.Equation(x[11] - x[0] + x[13] + x[15] + x[17] == 0)
    m.Equation(x[12] - x[1] + x[14] + x[16] + x[18] == 0)
    m.Equation(x[19] - 0.85*x[11] == 0)
    m.Equation(x[20] - 0.2*x[12] == 0)
    m.Equation(x[21] - 0.15*x[11] == 0)
    m.Equation(x[22] - 0.8*x[12] == 0)
    m.Equation(x[23] - 0.975*x[13] == 0)
    m.Equation(x[24] - 0.05*x[14] == 0)
    m.Equation(x[25] - 0.025*x[13] == 0)
    m.Equation(x[26] - 0.95*x[14] == 0)
    m.Equation(x[5] - x[15] - x[19] - x[23] == 0)
    m.Equation(x[6] - x[16] - x[20] - x[24] == 0)
    m.Equation(x[7] - x[17] - x[21] - x[25] == 0)
    m.Equation(x[8] - x[18] - x[22] - x[26] == 0)
    m.Equation(x[11] + x[12] - 2.5*x[28] >= 0)
    m.Equation(x[11] + x[12] - 25*x[28] <= 0)
    m.Equation(x[13] + x[14] - 2.5*x[27] >= 0)
    m.Equation(x[13] + x[14] - 25*x[27] <= 0)
    m.Equation(x[5] - 4*x[6] >= 0)
    m.Equation(x[8] - 3*x[7] >= 0)
    m.Equation(x[5] + x[6] <= 15)
    m.Equation(x[7] + x[8] <= 18)
    m.Equation(x[27] + x[28] >= 1)
    m.Minimize(10*x[9] - 35*x[5] - 30*x[8] + 8*x[10] + x[11] + x[12] + 4*x[13] + 4*x[14] + 50*x[27] + 2*x[28])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
