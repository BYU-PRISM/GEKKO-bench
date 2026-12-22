"""ex6_2_12

Set:          X2, MINLPLib
Application:  phase and chemical equilibrium, Gibbs energy minimization
Type:         NLP, minimize
Solver size:  4 variables (0 integer), 2 equations, 0 slacks
Model:        4 variables, 2 constraints (2 equalities), 4 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; functions: log division
Reference:    0.2891947485, best known (MINLPLib metadata)
Checked:      model equals the source; same answer
Source:       ex6_2_12.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.4994, lb=1e-07, ub=0.5))
    x.append(m.Var(0.0006, lb=1e-07, ub=0.5))
    x.append(m.Var(0.1179, lb=1e-07, ub=0.5))
    x.append(m.Var(0.3821, lb=1e-07, ub=0.5))
    m.Equation(x[0] + x[1] == 0.5)
    m.Equation(x[2] + x[3] == 0.5)
    m.Minimize(m.log(x[0]/(8*x[0] + x[2]))*x[0] + m.log(x[2]/(8*x[0] + x[2]))*x[2] + 0.0696225416798359*x[0]
        + 0.752006*x[2] + m.log(8*x[0] + 1.6*x[2])*(8*x[0] + 1.6*x[2])
        + 5*(m.log(x[0]/(5.00000397494442*x[0] + 0.480353357956269*x[2]))*x[0])
        + 3*(m.log(x[0]/(8.96062592375197*x[0] + 1.13841069150863*x[2]))*x[0])
        + 1.6*(m.log(x[2]/(1.69889877049372*x[0] + 1.6*x[2]))*x[2]) + m.log(x[1]/(8*x[1] + x[3]))*x[1]
        + m.log(x[3]/(8*x[1] + x[3]))*x[3] + 0.0696225416798359*x[1] + 0.752006*x[3]
        + m.log(8*x[1] + 1.6*x[3])*(8*x[1] + 1.6*x[3])
        + 5*(m.log(x[1]/(5.00000397494442*x[1] + 0.480353357956269*x[3]))*x[1])
        + 3*(m.log(x[1]/(8.96062592375197*x[1] + 1.13841069150863*x[3]))*x[1])
        + 1.6*(m.log(x[3]/(1.69889877049372*x[1] + 1.6*x[3]))*x[3]) - 8*(m.log(x[0])*x[0])
        - 1.6*(m.log(x[2])*x[2]) - 8*(m.log(x[1])*x[1]) - 1.6*(m.log(x[3])*x[3]))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
