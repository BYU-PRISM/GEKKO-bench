"""powellbs

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  Powell badly scaled problem. This problem is a sum of n-1 sets of 2 groups, both involving
              nonlinear elements and being of the least square type
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 0 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints;
              nonlinear constraints; functions: exp
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       powellbs.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0))
    x.append(m.Var(1))
    m.Equation(10000*(x[0]*x[1]) == 1)
    m.Equation(m.exp(-x[0]) + m.exp(-x[1]) == 1.0001)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
