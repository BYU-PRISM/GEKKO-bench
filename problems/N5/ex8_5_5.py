"""ex8_5_5

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  phase stability with an equation of state
Type:         NLP, minimize
Solver size:  5 variables (0 integer), 4 equations, 0 slacks
Model:        5 variables, 4 constraints (4 equalities), 9 linear or quadratic nonzeros
Features:     convexity not established; equality constraints only; quadratic constraints; nonlinear
              constraints; functions: log division
Reference:    -0.0107533524386, best known (SCIP on the source file)
Checked:      model equals the source; feasible, worse than the reference
Source:       ex8_5_5.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5) for _ in range(2)]
    x.append(m.Var(2))
    x += [m.Var(1) for _ in range(2)]
    m.Equation(x[2]**3 - (1 - x[4])*x[2]**2 + (x[3] - 3*x[4]**2 - 2*x[4])*x[2] - x[3]*x[4] + x[4]**3 + x[4]**2 == 0)
    m.Equation(x[3] - 0.884831*(x[0]*x[0]) - 0.555442*(x[0]*x[1]) - 0.555442*(x[1]*x[0]) - 0.427888*(x[1]*x[1]) == 0)
    m.Equation(x[4] - 0.0885973*x[0] - 0.0890893*x[1] == 0)
    m.Equation(x[0] + x[1] == 1)
    m.Minimize(2.5746329124341*x[0] + 0.54639755131421*x[1] + x[2] + x[0]*m.log(x[0]) + x[1]*m.log(x[1])
        - m.log(x[2] - x[4])
        - 0.353553390593274*(x[3]*m.log((x[2] + 2.41421356237309*x[4])/(x[2] - 0.414213562373095*x[4])))/x[4] - 1)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
