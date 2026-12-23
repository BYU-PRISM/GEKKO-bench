"""heart8ls

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Dipole model of the heart (6 x 6 version). This is the least squares version of problem HEART8
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 0 equations, 0 slacks
Model:        8 variables, 0 constraints (0 equalities), 0 linear or quadratic nonzeros
Features:     convexity not established; unconstrained
Reference:    5.91555160208e-29, local (Ipopt on the source file)
Checked:      model equals the source; same answer
Source:       heart8ls.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(1))
    x.append(m.Var(0))
    x += [m.Var(1) for _ in range(5)]
    m.Minimize((x[0] + x[1] + 0.69)*(x[0] + x[1] + 0.69) + (x[2] + x[3] + 0.044)*(x[2] + x[3] + 0.044)
        + (x[4]*x[0] + x[5]*x[1] - x[6]*x[2] - x[7]*x[3] + 1.57)*(x[4]*x[0] + x[5]*x[1] - x[6]*x[2] - x[7]*x[3] + 1.57)
        + (x[6]*x[0] + x[7]*x[1] + x[4]*x[2] + x[5]*x[3] + 1.31)*(x[6]*x[0] + x[7]*x[1] + x[4]*x[2] + x[5]*x[3] + 1.31)
        + (x[0]*(x[4]**2 - x[6]**2) - 2*(x[2]*x[4]*x[6]) + x[1]*(x[5]**2 - x[7]**2) - 2*(x[3]*x[5]*x[7]) + 2.65)*(x[0]*(x[4]**2 - x[6]**2) - 2*(x[2]*x[4]*x[6]) + x[1]*(x[5]**2 - x[7]**2) - 2*(x[3]*x[5]*x[7]) + 2.65)
        + (x[2]*(x[4]**2 - x[6]**2) + 2*(x[0]*x[4]*x[6]) + x[3]*(x[5]**2 - x[7]**2) + 2*(x[1]*x[5]*x[7]) - 2)*(x[2]*(x[4]**2 - x[6]**2) + 2*(x[0]*x[4]*x[6]) + x[3]*(x[5]**2 - x[7]**2) + 2*(x[1]*x[5]*x[7]) - 2)
        + (x[0]*x[4]*(x[4]**2 - 3*x[6]**2) + x[2]*x[6]*(x[6]**2 - 3*x[4]**2) + x[1]*x[5]*(x[5]**2 - 3*x[7]**2)
        + x[3]*x[7]*(x[7]**2 - 3*x[5]**2) + 12.6)*(x[0]*x[4]*(x[4]**2 - 3*x[6]**2) + x[2]*x[6]*(x[6]**2 - 3*x[4]**2) + x[1]*x[5]*(x[5]**2 - 3*x[7]**2)
        + x[3]*x[7]*(x[7]**2 - 3*x[5]**2) + 12.6)
        + (x[2]*x[4]*(x[4]**2 - 3*x[6]**2) - x[0]*x[6]*(x[6]**2 - 3*x[4]**2) + x[3]*x[5]*(x[5]**2 - 3*x[7]**2)
        - x[1]*x[7]*(x[7]**2 - 3*x[5]**2) - 9.48)*(x[2]*x[4]*(x[4]**2 - 3*x[6]**2) - x[0]*x[6]*(x[6]**2 - 3*x[4]**2) + x[3]*x[5]*(x[5]**2 - 3*x[7]**2)
        - x[1]*x[7]*(x[7]**2 - 3*x[5]**2) - 9.48))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
