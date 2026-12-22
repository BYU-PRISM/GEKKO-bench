"""ex14_2_5

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  homogeneous azeotropes
Type:         NLP, minimize
Solver size:  8 variables (0 integer), 5 equations, 4 slacks
Model:        4 variables, 5 constraints (1 equalities), 7 linear or quadratic nonzeros
Features:     convexity not established; nonlinear constraints; functions: division
Reference:    -9.91851468978e-09, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex14_2_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.937, lb=1e-06, ub=1))
    x.append(m.Var(1e-06, lb=1e-06, ub=1))
    x.append(m.Var(80.166, lb=60, ub=100))
    x.append(m.Var(0, lb=0))
    m.Equation(0.361872516756437*x[1]/(x[0] + 0.888649896608059*x[1]) - x[3]
        + 0.868134622480909*x[1]/(0.696880695582072*x[0] + x[1])
        - 0.361872516756437*(x[0]*x[1])/(x[0] + 0.888649896608059*x[1])**2
        - 0.604986259573375*(x[1]*x[0])/(0.696880695582072*x[0] + x[1])**2
        - 2755.64173589155/(x[2] + 219.161) <= -9.20816767045657)
    m.Equation(0.868134622480909*x[0]/(0.696880695582072*x[0] + x[1]) - x[3]
        + 0.361872516756437*x[0]/(x[0] + 0.888649896608059*x[1])
        - 0.321577974600906*(x[0]*x[1])/(x[0] + 0.888649896608059*x[1])**2
        - 0.868134622480909*(x[1]*x[0])/(0.696880695582072*x[0] + x[1])**2
        - 4117.06819797521/(x[2] + 227.438) <= -12.6599269316621)
    m.Equation((-(0.361872516756437*x[1]))/(x[0] + 0.888649896608059*x[1]) - x[3]
        - 0.868134622480909*x[1]/(0.696880695582072*x[0] + x[1])
        + 0.361872516756437*(x[0]*x[1])/(x[0] + 0.888649896608059*x[1])**2
        + 0.604986259573375*(x[1]*x[0])/(0.696880695582072*x[0] + x[1])**2
        + 2755.64173589155/(x[2] + 219.161) <= 9.20816767045657)
    m.Equation((-(0.868134622480909*x[0]))/(0.696880695582072*x[0] + x[1]) - x[3]
        - 0.361872516756437*x[0]/(x[0] + 0.888649896608059*x[1])
        + 0.321577974600906*(x[0]*x[1])/(x[0] + 0.888649896608059*x[1])**2
        + 0.868134622480909*(x[1]*x[0])/(0.696880695582072*x[0] + x[1])**2
        + 4117.06819797521/(x[2] + 227.438) <= 12.6599269316621)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(x[3])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
