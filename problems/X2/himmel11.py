"""himmel11

Set:          X2, MINLPLib
Application:  Test Problem
Type:         NLP, minimize
Solver size:  10 variables (0 integer), 4 equations, 1 slack
Model:        9 variables, 4 constraints (3 equalities), 10 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints
Reference:    -30665.53867, best known (MINLPLib metadata)
Checked:      model equals the source; the published solution is feasible in the Gekko model with the same
              objective; no solver tried here reached it
Source:       himmel11.nl
Also in:      X2/st_e28
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(78.62, lb=78, ub=102))
    x.append(m.Var(31.07, lb=27, ub=45))
    x.append(m.Var(35.22, lb=27, ub=45))
    x.append(m.Var(33.44, lb=33, ub=45))
    x.append(m.Var(44.18, lb=27, ub=45))
    x.append(m.Var(0, lb=0, ub=92))
    x.append(m.Var(90, lb=90, ub=110))
    x.append(m.Var(20, lb=20, ub=25))
    x.append(m.Var(0, lb=0))
    m.Equation(x[5] + 2*x[8] - 0.0056858*(x[3]*x[2]) - 0.0006262*(x[0]*x[4]) + 0.0022053*(x[1]*x[2]) == 85.334407)
    m.Equation(x[6] - 0.0071317*(x[3]*x[2]) - 0.0029955*(x[0]*x[3]) - 0.0021813*x[1]**2 == 80.51249)
    m.Equation(x[7] + 4*x[8] - 0.0047026*(x[1]*x[2]) - 0.0012547*(x[0]*x[1]) - 0.0019085*(x[1]*x[4]) == 9.300961)
    m.Equation(7*x[1] - x[0] - x[2] + 5*x[8] >= 0)
    m.Minimize(5000*x[8] + 5.3578547*x[1]**2 + 0.8356891*(x[0]*x[2]) + 37.293239*x[0] - 40792.141)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
