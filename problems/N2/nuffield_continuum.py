"""nuffield_continuum

Set:          N2, CUTE / CUTEst, AMPL versions
Application:  application not documented by the source
Type:         NLP, maximize
Solver size:  3 variables (0 integer), 1 equation, 1 slack
Model:        2 variables, 1 constraint (0 equalities), 3 linear or quadratic nonzeros
Features:     convexity not established; inequality constraints only
Reference:    2.54941568774, optimal (SCIP on the source file)
Checked:      model equals the source; same answer
Source:       nuffield_continuum.nl
"""
from gekko import GEKKO


def build(remote=False, relax=False):
    m = GEKKO(remote=remote)
    x = []
    x.append(m.Var(0.03, lb=0, ub=1))
    x.append(m.Var(0.1, lb=0, ub=1))
    m.Equation(x[0] - x[1] <= 0)
    m.Maximize(1.5*(1 - x[1])**2 - 3*x[0] - 1.25*(1 - x[1])**2 - 1.25*(1 - x[0])**2 - 0.125*x[0]**3
        - 0.75*((1 - x[0])*(1 - (1 - x[1])**2)) - 1.5*((1 - x[1])**2*(1 - (x[0] + x[1])/2))
        + 0.5*(1 - x[1])**3 + 4.5)
    m.options.IMODE = 3
    return m


if __name__ == "__main__":
    m = build()
    m.options.SOLVER = 3            # 1 APOPT, 2 BPOPT, 3 IPOPT, 4 CPOPT, or a solver name with an extension
    m.options.SOLVER_EXTENSION = 0  # 0, "AMPLPY", "PYOMO", "RUST"
    m.solve(disp=True)
    print("objective", m.options.OBJFCNVAL)
    m.cleanup()
