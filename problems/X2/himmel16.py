"""himmel16

Set:          X2, MINLPLib
Application:  Geometry
Type:         NLP, minimize
Solver size:  30 variables (0 integer), 21 equations, 15 slacks
Model:        15 variables, 21 constraints (6 equalities), 12 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; fixed variables
Reference:    -0.8660254038, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       himmel16.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Param(0))
    x += [m.Var(0.5) for _ in range(3)]
    x += [m.Var(0) for _ in range(2)]
    x += [m.Param(0) for _ in range(2)]
    x.append(m.Var(0.4))
    x += [m.Var(0.8) for _ in range(2)]
    x.append(m.Var(0.4))
    x += [m.Var(0) for _ in range(6)]
    m.Equation((x[0] - x[1])**2 + (x[6] - x[7])**2 <= 1)
    m.Equation((x[0] - x[2])**2 + (x[6] - x[8])**2 <= 1)
    m.Equation((x[0] - x[3])**2 + (x[6] - x[9])**2 <= 1)
    m.Equation((x[0] - x[4])**2 + (x[6] - x[10])**2 <= 1)
    m.Equation((x[0] - x[5])**2 + (x[6] - x[11])**2 <= 1)
    m.Equation((x[1] - x[2])**2 + (x[7] - x[8])**2 <= 1)
    m.Equation((x[1] - x[3])**2 + (x[7] - x[9])**2 <= 1)
    m.Equation((x[1] - x[4])**2 + (x[7] - x[10])**2 <= 1)
    m.Equation((x[1] - x[5])**2 + (x[7] - x[11])**2 <= 1)
    m.Equation((x[2] - x[3])**2 + (x[8] - x[9])**2 <= 1)
    m.Equation((x[2] - x[4])**2 + (x[8] - x[10])**2 <= 1)
    m.Equation((x[2] - x[5])**2 + (x[8] - x[11])**2 <= 1)
    m.Equation((x[3] - x[4])**2 + (x[9] - x[10])**2 <= 1)
    m.Equation((x[3] - x[5])**2 + (x[9] - x[11])**2 <= 1)
    m.Equation((x[4] - x[5])**2 + (x[10] - x[11])**2 <= 1)
    m.Equation(x[12] - 0.5*(x[0]*x[7] - x[6]*x[1]) == 0)
    m.Equation(x[13] - 0.5*(x[1]*x[8] - x[7]*x[2]) == 0)
    m.Equation(x[14] - 0.5*(x[2]*x[9] - x[8]*x[3]) == 0)
    m.Equation(x[15] - 0.5*(x[3]*x[10] - x[9]*x[4]) == 0)
    m.Equation(x[16] - 0.5*(x[4]*x[11] - x[10]*x[5]) == 0)
    m.Equation(x[17] - 0.5*(x[5]*x[6] - x[11]*x[0]) == 0)
    m.Minimize(-x[12] - x[13] - x[14] - x[15] - x[16] - x[17])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
