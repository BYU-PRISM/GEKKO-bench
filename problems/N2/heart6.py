"""heart6

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 6 equations, 0 slacks
Model:        6 variables, 6 constraints (6 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints;
              nonlinear constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       heart6.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0) for _ in range(2)]
    x += [m.Var(1) for _ in range(4)]
    m.Equation(x[2]*x[0] + x[3]*(-x[0] - 0.816) - x[4]*x[1] - x[5]*(-x[1] - 0.017) == -1.826)
    m.Equation(x[4]*x[0] + x[5]*(-x[0] - 0.816) + x[2]*x[1] + x[3]*(-x[1] - 0.017) == -0.754)
    m.Equation(x[0]*(x[2]**2 - x[4]**2) - 2*(x[1]*x[2]*x[4]) + (-x[0] - 0.816)*(x[3]**2 - x[5]**2)
        - 2*((-x[1] - 0.017)*x[3]*x[5]) == -4.839)
    m.Equation(x[1]*(x[2]**2 - x[4]**2) + 2*(x[0]*x[2]*x[4]) + (-x[1] - 0.017)*(x[3]**2 - x[5]**2)
        + 2*((-x[0] - 0.816)*x[3]*x[5]) == -3.259)
    m.Equation(x[0]*x[2]*(x[2]**2 - 3*x[4]**2) + x[1]*x[4]*(x[4]**2 - 3*x[2]**2)
        + (-x[0] - 0.816)*x[3]*(x[3]**2 - 3*x[5]**2) + (-x[1] - 0.017)*x[5]*(x[5]**2 - 3*x[3]**2) == -14.023)
    m.Equation(x[1]*x[2]*(x[2]**2 - 3*x[4]**2) - x[0]*x[4]*(x[4]**2 - 3*x[2]**2)
        + (-x[1] - 0.017)*x[3]*(x[3]**2 - 3*x[5]**2) - (-x[0] - 0.816)*x[5]*(x[5]**2 - 3*x[3]**2) == 15.467)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
