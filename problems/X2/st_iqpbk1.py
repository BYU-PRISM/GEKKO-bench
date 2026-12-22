"""st_iqpbk1

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         QP, minimize
Solver size:  15 variables (0 integer), 7 equations, 7 slacks
Model:        8 variables, 7 constraints (0 equalities), 14 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only
Reference:    -621.487825, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       st_iqpbk1.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0, lb=-1, ub=1))
    x.append(m.Var(0, lb=-2.1, ub=2))
    x.append(m.Var(0, lb=-3.2, ub=3))
    x.append(m.Var(0, lb=-4.3, ub=4))
    x.append(m.Var(0, lb=-5.4, ub=5))
    x.append(m.Var(0, lb=-6.5, ub=6))
    x.append(m.Var(0, lb=-7.6, ub=7))
    x.append(m.Var(0, lb=-8.7, ub=8))
    m.Equation(x[1] - x[0] >= -1)
    m.Equation(x[2] - x[1] >= -1.05)
    m.Equation(x[3] - x[2] >= -1.1)
    m.Equation(x[4] - x[3] >= -1.15)
    m.Equation(x[5] - x[4] >= -1.2)
    m.Equation(x[6] - x[5] >= -1.25)
    m.Equation(x[7] - x[6] >= -1.3)
    m.Minimize(0.845*(x[0]*x[0]) + 7*x[0] + 0.5*(x[0]*x[1]) + 6*x[1] + x[0]*x[2] + 5*x[2] + 1.5*(x[0]*x[3]) + 4*x[3]
        + 2*(x[0]*x[4]) + 3*x[4] + 2.5*(x[0]*x[5]) + 2*x[5] + 3*(x[0]*x[6]) + x[6] + 3.5*(x[0]*x[7])
        + 0.5*(x[1]*x[0]) + 0.845*(x[1]*x[1]) + 0.5*(x[1]*x[2]) + x[1]*x[3] + 1.5*(x[1]*x[4])
        + 2*(x[1]*x[5]) + 2.5*(x[1]*x[6]) + 3*(x[1]*x[7]) + x[2]*x[0] + 0.5*(x[2]*x[1])
        + 0.845*(x[2]*x[2]) + 0.5*(x[2]*x[3]) + x[2]*x[4] + 1.5*(x[2]*x[5]) + 2*(x[2]*x[6])
        + 2.5*(x[2]*x[7]) + 1.5*(x[3]*x[0]) + x[3]*x[1] + 0.5*(x[3]*x[2]) + 0.845*(x[3]*x[3])
        + 0.5*(x[3]*x[4]) + x[3]*x[5] + 1.5*(x[3]*x[6]) + 2*(x[3]*x[7]) + 2*(x[4]*x[0]) + 1.5*(x[4]*x[1])
        + x[4]*x[2] + 0.5*(x[4]*x[3]) + 0.845*(x[4]*x[4]) + 0.5*(x[4]*x[5]) + x[4]*x[6] + 1.5*(x[4]*x[7])
        + 2.5*(x[5]*x[0]) + 2*(x[5]*x[1]) + 1.5*(x[5]*x[2]) + x[5]*x[3] + 0.5*(x[5]*x[4])
        + 0.845*(x[5]*x[5]) + 0.5*(x[5]*x[6]) + x[5]*x[7] + 3*(x[6]*x[0]) + 2.5*(x[6]*x[1])
        + 2*(x[6]*x[2]) + 1.5*(x[6]*x[3]) + x[6]*x[4] + 0.5*(x[6]*x[5]) + 0.845*(x[6]*x[6])
        + 0.5*(x[6]*x[7]) + 3.5*(x[7]*x[0]) + 3*(x[7]*x[1]) + 2.5*(x[7]*x[2]) + 2*(x[7]*x[3])
        + 1.5*(x[7]*x[4]) + x[7]*x[5] + 0.5*(x[7]*x[6]) + 0.845*(x[7]*x[7]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
