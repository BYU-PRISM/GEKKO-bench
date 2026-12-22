"""hadamard_4

Set:          X2, MINLPLib
Application:  Linear Algebra
Type:         MINLP, maximize
Solver size:  18 variables (16 integer), 1 equation, 1 slack
Model:        17 variables, 1 constraint (0 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; mixed binary; inequality constraints only; nonlinear constraints
Reference:    3.0, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       hadamard_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    integer = not relax
    x = []
    x += [m.Var(0, lb=0, ub=1, integer=integer) for _ in range(16)]
    x.append(m.Var(0))
    m.Equation(x[0]*x[5]*x[10]*x[15] - x[16] - x[0]*x[5]*x[11]*x[14] + x[0]*x[7]*x[9]*x[14] - x[3]*x[4]*x[9]*x[14]
        + x[3]*x[4]*x[10]*x[13] - x[0]*x[7]*x[10]*x[13] + x[0]*x[6]*x[11]*x[13] - x[0]*x[6]*x[9]*x[15]
        + x[2]*x[4]*x[9]*x[15] - x[2]*x[4]*x[11]*x[13] + x[2]*x[7]*x[8]*x[13] - x[3]*x[6]*x[8]*x[13]
        + x[3]*x[6]*x[9]*x[12] - x[2]*x[7]*x[9]*x[12] + x[2]*x[5]*x[11]*x[12] - x[2]*x[5]*x[8]*x[15]
        + x[1]*x[6]*x[8]*x[15] - x[1]*x[6]*x[11]*x[12] + x[1]*x[7]*x[10]*x[12] - x[3]*x[5]*x[10]*x[12]
        + x[3]*x[5]*x[8]*x[14] - x[1]*x[7]*x[8]*x[14] + x[1]*x[4]*x[11]*x[14] - x[1]*x[4]*x[10]*x[15] >= 0)
    m.Maximize(x[16])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 1            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
