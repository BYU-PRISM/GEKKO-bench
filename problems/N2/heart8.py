"""heart8

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Dipole model of the heart (6 x 6 version)
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 8 equations, 0 slacks
Model:        8 variables, 8 constraints (8 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints;
              nonlinear constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       heart8.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(1))
    x.append(m.Var(0))
    x += [m.Var(1) for _ in range(5)]
    m.Equation(x[4]*x[0] + x[5]*x[1] - x[6]*x[2] - x[7]*x[3] == -1.57)
    m.Equation(x[6]*x[0] + x[7]*x[1] + x[4]*x[2] + x[5]*x[3] == -1.31)
    m.Equation(x[0]*(x[4]**2 - x[6]**2) - 2*(x[2]*x[4]*x[6]) + x[1]*(x[5]**2 - x[7]**2) - 2*(x[3]*x[5]*x[7]) == -2.65)
    m.Equation(x[2]*(x[4]**2 - x[6]**2) + 2*(x[0]*x[4]*x[6]) + x[3]*(x[5]**2 - x[7]**2) + 2*(x[1]*x[5]*x[7]) == 2)
    m.Equation(x[0]*x[4]*(x[4]**2 - 3*x[6]**2) + x[2]*x[6]*(x[6]**2 - 3*x[4]**2) + x[1]*x[5]*(x[5]**2 - 3*x[7]**2)
        + x[3]*x[7]*(x[7]**2 - 3*x[5]**2) == -12.6)
    m.Equation(x[2]*x[4]*(x[4]**2 - 3*x[6]**2) - x[0]*x[6]*(x[6]**2 - 3*x[4]**2) + x[3]*x[5]*(x[5]**2 - 3*x[7]**2)
        - x[1]*x[7]*(x[7]**2 - 3*x[5]**2) == 9.48)
    m.Equation(x[0] + x[1] == -0.69)
    m.Equation(x[2] + x[3] == -0.044)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
