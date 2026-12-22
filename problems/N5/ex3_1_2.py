"""ex3_1_2

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  quadratically constrained NLP (Floudas)
Type:         NLP, minimize
Solver size:  11 variables (0 integer), 6 equations, 6 slacks
Model:        5 variables, 6 constraints (0 equalities), 1 linear or quadratic nonzero
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -30665.5388363, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex3_1_2.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(78, lb=78, ub=102))
    x.append(m.Var(29.9953, lb=27, ub=45))
    x.append(m.Var(36.7758, lb=27, ub=45))
    x.append(m.Var(33, lb=33, ub=45))
    x.append(m.Var(45, lb=27, ub=45))
    m.Equation(0.0056858*(x[3]*x[2]) - 0.0022053*(x[1]*x[2]) + 0.0006262*(x[0]*x[4]) <= 6.665593)
    m.Equation(0.0022053*(x[1]*x[2]) - 0.0056858*(x[3]*x[2]) - 0.0006262*(x[0]*x[4]) <= 85.334407)
    m.Equation(0.0071317*(x[3]*x[2]) + 0.0021813*(x[1]*x[1]) + 0.0029955*(x[0]*x[3]) <= 29.48751)
    m.Equation(-(0.0071317*(x[3]*x[2])) - 0.0021813*(x[1]*x[1]) - 0.0029955*(x[0]*x[3]) <= -9.48751)
    m.Equation(0.0047026*(x[1]*x[2]) + 0.0019085*(x[1]*x[4]) + 0.0012547*(x[0]*x[1]) <= 15.599039)
    m.Equation(-(0.0047026*(x[1]*x[2])) - 0.0019085*(x[1]*x[4]) - 0.0012547*(x[0]*x[1]) <= -10.699039)
    m.Minimize(37.293239*x[0] + 0.8356891*(x[0]*x[2]) + 5.3578547*(x[1]*x[1]) - 40792.141)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
