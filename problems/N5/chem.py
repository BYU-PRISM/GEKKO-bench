"""chem

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  chemical equilibrium
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 4 equations, 0 slacks
Model:        11 variables, 4 constraints (4 equalities), 25 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; functions: log division
Reference:    -47.7065148445, best known (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       chem.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.001, lb=0.001) for _ in range(10)]
    x.append(m.Var(0.01, lb=0.01))
    m.Equation(x[0] + 2*x[1] + 2*x[2] + x[5] + x[9] == 2)
    m.Equation(x[3] + 2*x[4] + x[5] + x[6] == 1)
    m.Equation(x[2] + x[6] + x[7] + 2*x[8] + x[9] == 1)
    m.Equation(x[10] - x[0] - x[1] - x[2] - x[3] - x[4] - x[5] - x[6] - x[7] - x[8] - x[9] == 0)
    m.Minimize(x[0]*(m.log(x[0]/x[10]) - 6.05576803624071) + x[1]*(m.log(x[1]/x[10]) - 17.1307680362407)
        + x[2]*(m.log(x[2]/x[10]) - 34.0207680362407) + x[3]*(m.log(x[3]/x[10]) - 5.88076803624071)
        + x[4]*(m.log(x[4]/x[10]) - 24.6877680362407) + x[5]*(m.log(x[5]/x[10]) - 14.9527680362407)
        + x[6]*(m.log(x[6]/x[10]) - 24.0667680362407) + x[7]*(m.log(x[7]/x[10]) - 10.6747680362407)
        + x[8]*(m.log(x[8]/x[10]) - 26.6287680362407) + x[9]*(m.log(x[9]/x[10]) - 22.1447680362407))
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
