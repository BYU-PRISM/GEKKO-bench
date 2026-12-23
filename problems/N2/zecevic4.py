"""zecevic4

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, minimize
Solver size:  6 variables (0 integer), 4 equations, 2 slacks
Model:        2 variables, 4 constraints (2 equalities), 8 linear or quadratic nonzeros
Features:     nonconvex; quadratic constraints; two-sided rows
Reference:    7.5575068551, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       zecevic4.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.1))
    x.append(m.Var(-0.1))
    m.Equation(x[0]*x[1] - x[0] - x[1] <= 0)
    m.Equation(-x[0] - x[1] <= -3)
    r0 = m.Var(0, lb=0, ub=10)
    m.Equation(r0 == x[0])
    r1 = m.Var(0, lb=0, ub=10)
    m.Equation(r1 == x[1])
    m.Minimize(6*x[0]**2 - 60*x[0] - 8*x[1] + x[1]**2 + 166)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
