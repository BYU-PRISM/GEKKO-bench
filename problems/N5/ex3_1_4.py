"""ex3_1_4

Set:          N5, GLOBALLib and AMPL nlmodels
Application:  quadratically constrained NLP (Floudas)
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 3 equations, 3 slacks
Model:        3 variables, 3 constraints (0 equalities), 11 linear or quadratic nonzeros
Features:     nonconvex; inequality constraints only; quadratic constraints
Reference:    -4.00000007755, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       ex3_1_4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.5, lb=0, ub=2))
    x.append(m.Var(0, lb=0))
    x.append(m.Var(3, lb=0, ub=3))
    m.Equation(9*x[1] - 20*x[0] - 13*x[2] + x[0]*(4*x[0] - 2*x[1] + 2*x[2]) + x[1]*(2*x[1] - 2*x[0] - x[2])
        + x[2]*(2*x[0] - x[1] + 2*x[2]) >= -24)
    m.Equation(x[0] + x[1] + x[2] <= 4)
    m.Equation(3*x[1] + x[2] <= 6)
    m.Minimize(x[1] - 2*x[0] - x[2])
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
