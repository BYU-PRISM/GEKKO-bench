"""gottfr

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  The GOTTFR problem from Sisser
Type:         NLP, minimize
Solver size:  2 variables (0 integer), 2 equations, 0 slacks
Model:        2 variables, 2 constraints (2 equalities), 2 linear or quadratic nonzeros
Features:     nonconvex; equality constraints only; no objective (feasibility); quadratic constraints
Reference:    0.0, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       gottfr.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x += [m.Var(0.5) for _ in range(2)]
    m.Equation(x[0] - 0.1136*((x[0] + 3*x[1])*(1 - x[0])) == 0)
    m.Equation(x[1] + 7.5*((2*x[0] - x[1])*(1 - x[1])) == 0)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "EOPT"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
