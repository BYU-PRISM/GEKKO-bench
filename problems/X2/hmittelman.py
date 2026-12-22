"""hmittelman

Set:          X2, MINLPLib
Application:  application not documented by the source
Type:         MINLP, minimize
Solver size:  23 variables (16 integer), 7 equations, 7 slacks
Model:        16 variables, 7 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; pure binary; inequality constraints only; nonlinear constraints
Reference:    13.0, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       hmittelman.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x.append(m.Var(0.171747132, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.843266708, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.550375356, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.301137904, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.292212117, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.224052867, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.349830504, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.998117627, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.578733378, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.991133039, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.130692483, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.639718759, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.250080533, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.668928609, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.435356381, lb=0, ub=1, integer=integer))
    x.append(m.Var(0.159517864, lb=0, ub=1, integer=integer))
    m.Equation(3*(x[4]*x[6]*x[8]*x[9]*x[12]*x[13]*x[14]) - 12*(x[0]*x[1]*x[2]*x[3]*x[7]*x[10])
        - 8*(x[2]*x[3]*x[5]*x[6]*x[7]) + x[2]*x[3]*x[7]*x[10] - 7*(x[0]*x[1]*x[10]*x[11])
        + 2*(x[15]*x[12]*x[13]*x[14]) <= -2)
    m.Equation(x[0]*x[1]*x[2]*x[3]*x[7]*x[10] - 10*(x[2]*x[3]*x[5]*x[6]*x[7]) - 5*(x[5]*x[6]*x[7]*x[11])
        + x[5]*x[6]*x[8]*x[12]*x[14] + 7*(x[8]*x[9]*x[12]*x[14]) + x[4]*x[9]*x[12]*x[13]*x[14] <= -1)
    m.Equation(5*(x[4]*x[6]*x[8]*x[9]*x[12]*x[13]*x[14]) - 3*(x[0]*x[1]*x[2]*x[3]*x[7]*x[10])
        - x[2]*x[3]*x[5]*x[6]*x[7] - 2*(x[4]*x[9]*x[12]*x[13]*x[14]) + x[15]*x[12]*x[13]*x[14] <= -1)
    m.Equation(3*(x[0]*x[1]*x[2]*x[3]*x[7]*x[10]) - 5*(x[4]*x[6]*x[8]*x[9]*x[12]*x[13]*x[14])
        + x[2]*x[3]*x[5]*x[6]*x[7] + 2*(x[4]*x[9]*x[12]*x[13]*x[14]) - x[15]*x[12]*x[13]*x[14] <= 1)
    m.Equation(x[8]*x[9]*x[12]*x[14] - 4*(x[2]*x[3]*x[5]*x[6]*x[7]) - 2*(x[2]*x[3]*x[7]*x[10])
        - 5*(x[5]*x[6]*x[8]*x[12]*x[14]) - 9*(x[4]*x[9]*x[12]*x[13]*x[14]) - 2*(x[0]*x[1]*x[10]*x[11]) <= -3)
    m.Equation(9*(x[0]*x[1]*x[2]*x[3]*x[7]*x[10]) - 12*(x[2]*x[3]*x[7]*x[10]) - 7*(x[5]*x[6]*x[7]*x[11])
        + 6*(x[5]*x[6]*x[8]*x[12]*x[14]) + 2*(x[4]*x[9]*x[12]*x[13]*x[14]) - 15*(x[0]*x[1]*x[10]*x[11])
        + 3*(x[15]*x[12]*x[13]*x[14]) <= -7)
    m.Equation(5*(x[0]*x[1]*x[2]*x[3]*x[7]*x[10]) - 8*(x[4]*x[6]*x[8]*x[9]*x[12]*x[13]*x[14])
        + 2*(x[2]*x[3]*x[5]*x[6]*x[7]) - 7*(x[2]*x[3]*x[7]*x[10]) - x[5]*x[6]*x[7]*x[11]
        - 5*(x[8]*x[9]*x[12]*x[14]) - 10*(x[0]*x[1]*x[10]*x[11]) <= -1)
    m.Minimize(10*(x[4]*x[6]*x[8]*x[9]*x[12]*x[13]*x[14]) + 7*(x[0]*x[1]*x[2]*x[3]*x[7]*x[10])
        + x[2]*x[3]*x[5]*x[6]*x[7] + 12*(x[2]*x[3]*x[7]*x[10]) + 8*(x[5]*x[6]*x[7]*x[11])
        + 3*(x[5]*x[6]*x[8]*x[12]*x[14]) + x[8]*x[9]*x[12]*x[14] + 5*(x[4]*x[9]*x[12]*x[13]*x[14])
        + 3*(x[0]*x[1]*x[10]*x[11]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
